from app.embedding import get_embedding_model

embedding_model = get_embedding_model()

text = "Retrieval Augmented Generation helps AI answer questions using documents."

vector = embedding_model.embed_query(text)

print("Embedding generated successfully!")
print("Vector dimensions:", len(vector))
print("First 5 values:", vector[:5])