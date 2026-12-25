from app.rag_chain import generate_answer

question = "What is Retrieval-Augmented Generation?"

result = generate_answer(question)

print("\nAI Answer:")
print(result["answer"])

print("\nSources:")
for source in result["sources"]:
    print(source)