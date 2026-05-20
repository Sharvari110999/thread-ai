import chromadb


client = chromadb.PersistentClient(
    path="data/chroma_db"
)

collection = client.get_or_create_collection(
    name="meeting_memory"
)

def store_meeting_embedding(
    meeting_id,
    text,
    embedding,
    metadata
):

    collection.add(
        ids=[meeting_id],
        documents=[text],
        embeddings=[embedding.tolist()],
        metadatas=[metadata]
    )
    
# def search_similar_meetings(
#     query,
#     n_results=3
# ):

#     results = collection.query(
#         query_texts=[query],
#         n_results=n_results
#     )

#     return results

def search_similar_meetings(
    query,
    n_results=5
):

    results = collection.query(
        query_texts=[query],
        n_results=n_results
    )

    formatted_results = []

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]

    for doc, metadata, distance in zip(
        documents,
        metadatas,
        distances
    ):

        formatted_results.append({
            "document": doc,
            "metadata": metadata,
            "similarity_score": 1 - distance
        })

    return formatted_results