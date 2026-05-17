from backend.extractor import extract_meeting_info
from backend.memory import save_meeting


transcript = """
John: We still haven't finalized deployment.

Sarah: Kubernetes costs are becoming a blocker.

Mike: Let's postpone migration until next sprint.
"""

analysis = extract_meeting_info(transcript)

filepath = save_meeting(transcript, analysis)

print(f"Meeting saved to: {filepath}")