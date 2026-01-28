## SETUP INSTRUCTIONS

1. clone the GitHub repository

NEXT STEPS ARE DONE IN PYCHARM TERMINAL

2. cd C:\Users\User\PycharmProjects\testassignment
3. pip install -r requirements.txt

installed the requirements

4. uvicorn app.main:app --reload

MUST SEE: INFO:     Application startup complete.

## EXAMPLES
curl -X 'POST' \
  'http://127.0.0.1:8000/upload' \
  -H 'accept: application/json' \
  -H 'Content-Type: multipart/form-data' \
  -F 'file=@TechAssignment_AI Backend Developer.pdf;type=application/pdf'

request URL - http://127.0.0.1:8000/upload

response
{
  "document_id": "4d336d09-d817-4b7f-b3ae-399820e90179",
  "filename": "TechAssignment_AI Backend Developer.pdf",
  "extracted_text_preview": "Assignment 1: AI-driven Document Insight Service \nDescription \nBuild a Python-based REST API
(FastAPI or Flask) that: \n \nIngests PDF or image documents (e.g., scanned contracts, invoices) and extracts text
\n(via EasyOCR, PyMuPDF, or both, or other – choose to demonstrate). \n \nAnswers user questions about the uploaded
documents using a QA model (e.g., \nDistilBERT QA or any other transformer, local or any LLM via API). \n Find or create
random/dummy test docs (store in Github repo). \nCore Requirements \n POST /upload: accept one or more documents, store
them for session-based or user-\nbased retrieval. \n POST /ask: take a question, run a QA pipeline over the stored documents,
and return \nthe answer. \n Dockerize the entire application. \nOptional Enhancements (pick at least one) \n \nIntegrate
Named Entity Recognition (choose model) to highlight entities in responses. \n \nImplement Retrieval-Augmented Generation
(RAG) with embeddings (FAISS or similar) \nfor improved context retrieval. \n \nAdd a caching layer (Redis or other)
to store and quickly fetch document embeddings. \nGeneral Optional Enhancements (pick any) \n UI: Prototype with Gradio
or Streamlit to demonstrate the workflow. \n MLOps: Modular packaging, CI/CD integration, structured logging, monitoring.
\n Performance: Profile model inference latency or API throughput and optimize. \n Security: JWT authentication,
input sanitization, rate limiting. \nChatGPT/LLM Usage \nYou may use ChatGPT or any LLM to accelerate development.
Just be ready to explain how \nyou validated AI-generated code, and why you chose the final approach.
\nDelivery \nHost your solution in a GitHub repository. Your README.md must include: \n \nSetup instructions \n \nManual
installation and Docker option instructions \n \nExample API requests and responses \n \nBrief description of your approach
(tools/models chosen and why) \n \nOptional: screenshots, demo video, or other creative additions \nAny extra creative feature
beyond the above is a big plus. Show us your ingenuity!"
}

response headers
 content-length: 2243 
 content-type: application/json 
 date: Wed,28 Jan 2026 14:01:53 GMT 
 server: uvicorn 

## BRIEF DESCRIPTION 
This app lets you upload PDFs or images, extracts text using PyMuPDF (for PDFs) or EasyOCR (for images/PDFs without text),
and answers questions with DistilBERT. Named entities in the answers are identified using a BERT-based NER model.
The API is built with FastAPI, providing a simple interface to upload documents and query them.