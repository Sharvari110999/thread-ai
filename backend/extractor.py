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

Required JSON format:

{{
    "decisions": [],
    "blockers": [],
    "unresolved_questions": [],
    "people": [],
    "dependencies": []
}}

Transcript:
{transcript}
"""

    response = query_llm(prompt)

    cleaned_response = response.replace("```json", "").replace("```", "").strip()
   
    # convert text into dict
    parsed_json = json.loads(cleaned_response)

    meeting_analysis = MeetingAnalysis(**parsed_json)

    return meeting_analysis