from app.vector_store import search_similar_documents
from app.llm import get_llm


def generate_answer(question: str):
    # Step 1: Retrieve relevant documents
    documents = search_similar_documents(question, k=3)

    # Step 2: Build context
    context = "\n\n".join(
        [doc.page_content for doc in documents]
    )

    # Step 3: Initialize Gemini
    llm = get_llm()

    # Step 4: Create prompt
    prompt = f"""
    You are a helpful AI assistant.
    Answer the question using only the provided context.

    If the answer is not available in the context,
    say that you don't know based on the uploaded documents.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    # Step 5: Generate answer
    response = llm.invoke(prompt)

    return {
        "answer": response.text,
        "sources": [
            doc.metadata for doc in documents
        ]
    }