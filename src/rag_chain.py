import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_answer(question, retrieved_results, answer_style="Simple"):
    documents = retrieved_results["documents"][0]
    metadatas = retrieved_results["metadatas"][0]

    context_parts = []

    for doc, metadata in zip(documents, metadatas):
        context_parts.append(f"Page {metadata['page']}:\n{doc}")

    context = "\n\n".join(context_parts)

    prompt = f"""
You are a helpful study assistant.

Answer style: {answer_style}

Use only the context below to answer the question.
If the answer is not in the context, say you cannot find it in the uploaded PDF.

Context:
{context}

Question:
{question}
"""

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    return response.output_text