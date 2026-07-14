import json

from backend.llm import query_llm
from backend.schemas import MeetingAnalysis


def extract_meeting_info(transcript: str):

    prompt = f"""
You are an AI meeting intelligence system.

Analyze the meeting transcript carefully.

Definitions:

- decisions:
final choices or agreed actions

- blockers:
problems, risks, delays, cost issues, obstacles, limitations

- unresolved_questions:
topics still undecided or unclear

- people:
all participant names

- dependencies:
things dependent on another system, team, or process

Return ONLY valid JSON.
Do not include markdown.
Do not include explanations.
Do not include code fences.
Do not include comments.
The values in every array must be plain strings.

Required JSON format:

{{
    "decisions": [
        "Use ChromaDB for vector storage",
        "Postpone OAuth migration"
    ],
    "blockers": [
        "Search UI is incomplete",
        "No production meeting data"
    ],
    "unresolved_questions": [
        "Should we migrate to OAuth?"
    ],
    "people": [
        "Alice",
        "Bob",
        "Sarah"
    ],
    "dependencies": [
        "Authentication depends on Sprint 9"
    ]
}}

IMPORTANT RULES:

- Every array MUST contain ONLY plain strings.
- Do NOT return objects.
- Do NOT return dictionaries.
- Do NOT use keys like:
  - action
  - person
  - owner
  - status
  - topic
- Do NOT wrap strings inside JSON objects.
- If a category has no items, return an empty array.
- Return ONLY the JSON object and nothing else.

Transcript:
{transcript}
"""

    response = query_llm(prompt)

    cleaned_response = response.replace("```json", "").replace("```", "").strip()
   
    # convert text into dict
    parsed_json = json.loads(cleaned_response)

    meeting_analysis = MeetingAnalysis(**parsed_json)

    return meeting_analysis