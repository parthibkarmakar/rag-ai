from app.llm import get_llm

llm = get_llm()

response = llm.invoke(
    "Explain Retrieval-Augmented Generation in two sentences."
)

print("\nGemini Response:")
print(response.content)