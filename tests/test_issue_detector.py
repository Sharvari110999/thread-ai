from backend.memory import load_meetings
from backend.issue_detector import detect_repeated_blockers


meetings = load_meetings()

repeated_issues = detect_repeated_blockers(meetings)

print(repeated_issues)