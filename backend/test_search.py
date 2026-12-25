from app.vector_store import search_similar_documents

query = "What is Retrieval Augmented Generation?"

results = search_similar_documents(query, k=3)

print("\nSearch Results:")

for index, result in enumerate(results):
    print(f"\nResult {index + 1}:")
    print("Content:", result.page_content)
    print("Metadata:", result.metadata)