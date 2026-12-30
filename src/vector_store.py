#This file stores and searches your chunks.
#After you create embeddings, you put them into a vector database like ChromaDB.

import chromadb

chroma_client = chromadb.Client()

def create_collection(collection_name="pdf_chunks"):
    return chroma_client.get_or_create_collection(name=collection_name)


def add_chunks_to_collection(collection, chunks, create_embedding):
    for i, chunk in enumerate(chunks):
        embedding = create_embedding(chunk["text"])

        collection.add(
            ids=[str(i)],
            embeddings=[embedding],
            documents=[chunk["text"]],
            metadatas=[{"page": chunk["page"]}]
        )


def search_collection(collection, question, create_embedding, n_results=4):
    question_embedding = create_embedding(question)

    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=n_results
    )

    return results