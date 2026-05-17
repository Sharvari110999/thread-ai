import json

from backend.llm import query_llm
from backend.schemas import MeetingAnalysis


def extract_meeting_info(transcript: str):

    prompt = f"""
You are an AI meeting analyst.

Analyze the following meeting transcript.

Extract:
- decisions
- blockers
- unresolved_questions
- people
- dependencies

Return ONLY valid JSON.

Transcript:
{transcript}
"""

    response = query_llm(prompt)

    cleaned_response = response.replace("```json", "").replace("```", "").strip()
    print(type(cleaned_response))
    # convert text into dict
    parsed_json = json.loads(cleaned_response)
    print(type(parsed_json))
    meeting_analysis = MeetingAnalysis(**parsed_json)

    return meeting_analysis