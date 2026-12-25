from app.document_loader import load_document
from app.text_splitter import split_text
from app.vector_store import add_documents_to_vector_store

file_path = "uploads/sample.txt"

# Step 1: Load document
text = load_document(file_path)

# Step 2: Split document into chunks
chunks = split_text(text)

# Step 3: Store chunks in ChromaDB
total_chunks = add_documents_to_vector_store(
    chunks,
    "sample.txt"
)

print("Document stored successfully!")
print("Total chunks stored:", total_chunks)