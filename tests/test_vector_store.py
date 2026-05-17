from backend.embeddings import generate_embedding
from backend.vector_store import store_meeting_embedding


text = "Kubernetes costs are becoming a blocker"

embedding = generate_embedding(text)

store_meeting_embedding(
    meeting_id="meeting_1",
    text=text,
    embedding=embedding,
    metadata={
        "type": "blocker"
    }
)

print("Embedding stored successfully")