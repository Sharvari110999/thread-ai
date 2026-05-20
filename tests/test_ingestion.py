from backend.ingestion import ingest_meeting


transcript = """
Emma: Infrastructure spending is becoming difficult to manage.

Liam: Kubernetes costs continue to increase.

Sophia: We should delay cloud expansion.
"""

analysis = ingest_meeting(transcript)

print(analysis)
