# memory to save the meeting for future

import json
from datetime import datetime
from pathlib import Path


DATA_DIR = Path("data/meetings")

DATA_DIR.mkdir(parents=True, exist_ok=True)


def save_meeting(transcript: str, analysis):

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

# analysis is a Pydantic object. model_dump converts Python object into dict
    meeting_data = {
        "timestamp": timestamp,
        "transcript": transcript,
        "analysis": analysis.model_dump()
    }

    filepath = DATA_DIR / f"meeting_{timestamp}.json"

    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(meeting_data, f, indent=4)

    return filepath

def load_meetings():

    meetings = []

    for filepath in DATA_DIR.glob("*.json"):

        with open(filepath, "r", encoding="utf-8") as f:

            meeting_data = json.load(f)

            meetings.append(meeting_data)

    return meetings