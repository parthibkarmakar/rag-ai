from app.document_loader import load_document
from app.text_splitter import split_text

file_path = "uploads/sample.txt"

text = load_document(file_path)

print("\nExtracted Text:")
print(text)

chunks = split_text(text)

print("\nTotal Chunks:", len(chunks))

for index, chunk in enumerate(chunks):
    print(f"\nChunk {index + 1}:")
    print(chunk)