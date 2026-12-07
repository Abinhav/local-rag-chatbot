
from similarity_search import search_similar_chunks
from llm_generator import generate_response


def build_context(retrieved_chunks):
    context_parts = []

    for index, chunk in enumerate(retrieved_chunks, start=1):

        source_info = (
            f"Source: {chunk['document_name']}\n"
            f"Page: {chunk['page_number']}\n"
        )

        context_part = (
            f"[Context {index}]\n"
            f"{source_info}"
            f"Content: {chunk['chunk_text']}\n"
        )

        context_parts.append(context_part)

    return "\n".join(context_parts)


def generate_rag_answer(question):

    if not question or not question.strip():
        raise ValueError("Question cannot be empty")

    print("\nSearching relevant document chunks...")

    retrieved_chunks = search_similar_chunks(
        question,
        top_k=3
    )

    # Step 1: Check whether relevant information exists
    if not retrieved_chunks:
        return {
            "answer": "The information is not available in the document.",
            "sources": []
        }

    print("Relevant chunks found:", len(retrieved_chunks))

    # Step 2: Build context from retrieved chunks
    context = build_context(retrieved_chunks)

    # Step 3: Create a context-based prompt
    prompt = f"""
You are a document question-answering assistant.

Follow these rules strictly:

1. Answer only using the provided context.
2. Do not use outside knowledge.
3. Do not invent information.
4. Answer the user's question clearly.
5. If the answer is unavailable in the context,
   respond exactly:
   "The information is not available in the document."

Context:
{context}

Question:
{question}

Answer:
"""

    # Step 4: Send context and question to Qwen
    print("Generating answer using Qwen...\n")

    answer = generate_response(prompt)

    # Step 5: Prepare source information
    sources = []

    for chunk in retrieved_chunks:
        source = {
            "document": chunk["document_name"],
            "page": chunk["page_number"],
            "similarity": round(chunk["similarity"], 4)
        }

        if source not in sources:
            sources.append(source)

    return {
        "answer": answer,
        "sources": sources
    }


if __name__ == "__main__":

    question = "Explain quantum physics and black holes."

    print("User Question:", question)

    result = generate_rag_answer(question)

    print("\nFinal Answer:")
    print(result["answer"])

    print("\nSources:")

    if result["sources"]:
        for source in result["sources"]:
            print(
                f"Document: {source['document']} | "
                f"Page: {source['page']} | "
                f"Similarity: {source['similarity']}"
            )
    else:
        print("No sources found.")
