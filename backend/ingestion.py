from backend.extractor import extract_meeting_info
from backend.memory import save_meeting
from backend.embeddings import generate_embedding
from backend.vector_store import store_meeting_embedding


def ingest_meeting(transcript: str):

    analysis = extract_meeting_info(transcript)

    filepath = save_meeting(transcript, analysis)

    meeting_id = filepath.stem

    for blocker in analysis.blockers:

        embedding = generate_embedding(blocker)

        store_meeting_embedding(
            meeting_id=f"{meeting_id}_{blocker}",
            text=blocker,
            embedding=embedding,
            metadata={
                "type": "blocker",
                "meeting_id": meeting_id
            }
        )

    return analysis