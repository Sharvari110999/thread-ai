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
    
def search_similar_meetings(
    query,
    n_results=3
):

    results = collection.query(
        query_texts=[query],
        n_results=n_results
    )

    return results