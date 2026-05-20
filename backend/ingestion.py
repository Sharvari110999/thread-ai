from backend.extractor import extract_meeting_info
from backend.memory import save_meeting
from backend.embeddings import generate_embedding
from backend.vector_store import store_meeting_embedding

def create_meeting_summary(analysis):

    summary = f"""
Decisions:
{", ".join(analysis.decisions)}

Blockers:
{", ".join(analysis.blockers)}

Unresolved Questions:
{", ".join(analysis.unresolved_questions)}

Dependencies:
{", ".join(analysis.dependencies)}
"""

    return summary.strip()

def ingest_meeting(transcript: str):

    analysis = extract_meeting_info(transcript)

    filepath = save_meeting(transcript, analysis)

    meeting_id = filepath.stem

    summary = create_meeting_summary(analysis)

    embedding = generate_embedding(summary)

    store_meeting_embedding(
        meeting_id=meeting_id,
        text=summary,
        embedding=embedding,
        metadata={
            "meeting_id": meeting_id,
            "type": "meeting_summary"
        }
    )

    return analysis