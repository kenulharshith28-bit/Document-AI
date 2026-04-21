import chromadb
from sentence_transformers import SentenceTransformer

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.PersistentClient(path="data/chroma_db")
collection = client.get_or_create_collection(name="documents")


def clear_collection():
    global collection
    try:
        client.delete_collection("documents")
    except:
        pass
    collection = client.get_or_create_collection(name="documents")


def store_chunks(chunks):
    clear_collection()

    for i, chunk in enumerate(chunks):
        embedding = embedding_model.encode(chunk).tolist()

        collection.add(
            ids=[f"chunk_{i}"],
            embeddings=[embedding],
            documents=[chunk]
        )


def retrieve_relevant_chunks(question, top_k=3):
    question_embedding = embedding_model.encode(question).tolist()

    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=top_k
    )

    if results and results["documents"]:
        return results["documents"][0]

    return []
