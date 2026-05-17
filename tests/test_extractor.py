from backend.extractor import extract_meeting_info
# Proof of Capability: Can local LLM perform structured extraction?

transcript = """
John: We still haven't finalized deployment.

Sarah: Kubernetes costs are becoming a blocker.

Mike: Let's postpone migration until next sprint.
"""

result = extract_meeting_info(transcript)

print(result)
print(type(result))