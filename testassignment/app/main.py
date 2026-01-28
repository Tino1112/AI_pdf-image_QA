import io
import easyocr
import numpy as np
from PIL import Image
import fitz  # PyMuPDF
from uuid import uuid4
from pydantic import BaseModel
from transformers import pipeline
from fastapi import FastAPI, UploadFile, File, HTTPException

# ================ #
#     GLOBALS      #
# ================ #
app = FastAPI()

DOCUMENT_STORE = {}

ocr_reader = easyocr.Reader(["en"], gpu=False)
qa_pipeline = pipeline("question-answering", model="distilbert-base-cased-distilled-squad")

ner_pipeline = pipeline("ner", model="dslim/bert-base-NER")

# ================ #
# HELPER FUNCTIONS #
# ================ #

def extract_pdf_text(file_bytes: bytes) -> str:
    """
    Extract text from a PDF using PyMuPDF.
    Falls back to OCR if no text is found.
    """
    text = ""

    with fitz.open(stream=file_bytes, filetype="pdf") as doc:
        for page in doc:
            text += page.get_text()

    return text.strip()


def extract_image_text(file_bytes: bytes) -> str:
    """
    Extract text from an image using EasyOCR.
    """
    image = Image.open(io.BytesIO(file_bytes))
    image_np = np.array(image)

    results = ocr_reader.readtext(image_np)
    return " ".join([res[1] for res in results])

class QuestionRequest(BaseModel):
    question: str
    document_id: str

# ============ #
#    ROUTES    #
# ============ #
@app.get("/")
def read_root():
    return {"message": "PDF/image ai QA"}


@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    doc_id = str(uuid4())
    file_bytes = await file.read()
    filename = file.filename.lower()

    file_data = {
        'document_id': doc_id,
        'filename': file.filename,
        'extracted_text_preview': None
    }

    if filename.endswith(".pdf"):
        text = extract_pdf_text(file_bytes)

        # OCR as fallback
        if not text:
            text = extract_image_text(file_bytes)

    elif filename.endswith((".png", ".jpg", ".jpeg")):
        text = extract_image_text(file_bytes)

    else:
        raise HTTPException(status_code = 400, detail = "Unsupported file type. Upload PDF or image.")

    if not text.strip():
        raise HTTPException(
            status_code=400,
            detail="No text could be extracted from the document."
        )

    DOCUMENT_STORE[doc_id] = {
        'filename': file.filename,
        'text': text
    }

    file_data['extracted_text_preview'] = text

    return file_data

@app.post("/ask")
def ask_question(payload: QuestionRequest):
    document = DOCUMENT_STORE.get(payload.document_id)

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    qa_result = qa_pipeline(
        question=payload.question,
        context=document["text"]
    )

    entities = ner_pipeline(qa_result["answer"])

    return {
        "answer": qa_result["answer"],
        "confidence": float(qa_result["score"]),
        "entities": [
            {
                "text": ent["word"],
                "label": ent["entity_group"]
            }
            for ent in entities
        ]
    }


