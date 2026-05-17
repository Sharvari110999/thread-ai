from backend.extractor import extract_meeting_info
from backend.memory import save_meeting


transcript = """
Alice: Kubernetes costs are still too high.

Bob: Deployment delays continue to affect the project.

Sarah: We should revisit infrastructure planning.
"""

analysis = extract_meeting_info(transcript)

save_meeting(transcript, analysis)

print("Second meeting saved")