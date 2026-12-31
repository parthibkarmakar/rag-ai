
from pydantic import BaseModel
from app.rag_chain import generate_answer
from app.document_loader import load_document
from app.text_splitter import split_text
from app.vector_store import add_documents_to_vector_store
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Create FastAPI application
app = FastAPI(
    title="RAG AI Assistant",
    description="An AI-powered document question-answering system",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Root endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to RAG AI Assistant!",
        "status": "Backend is running successfully"
    }

# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "RAG AI backend is working!"
    }

import os
import shutil

UPLOAD_DIR = "uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    allowed_extensions = [".pdf", ".docx", ".txt"]

    file_extension = os.path.splitext(file.filename)[1].lower()

    if file_extension not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail="Only PDF, DOCX, and TXT files are allowed."
        )

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    try:
        # Step 1: Save uploaded document
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Step 2: Extract document text
        text = load_document(file_path)

        if not text.strip():
            raise ValueError("No readable text found in document.")

        # Step 3: Split text into chunks
        chunks = split_text(text)

        if not chunks:
            raise ValueError("Document could not be split into chunks.")

        # Step 4: Generate embeddings and store in ChromaDB
        total_chunks = add_documents_to_vector_store(
            chunks,
            file.filename
        )

        return {
            "message": "Document processed and uploaded successfully!",
            "filename": file.filename,
            "total_chunks": total_chunks
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Document processing failed: {str(e)}"
        )

class ChatRequest(BaseModel):
    question: str


@app.post("/chat")
async def chat(request: ChatRequest):
    try:
        result = generate_answer(request.question)

        return {
            "answer": result["answer"],
            "sources": result["sources"]
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
