# pydantic used for schama validation if model returns decision: "postpone meeting" rather than decision:["postpone meeting"] error will be detected
from pydantic import BaseModel
from typing import List

# structure of AI memory
class MeetingAnalysis(BaseModel):
    decisions: List[str]
    blockers: List[str]
    unresolved_questions: List[str]
    people: List[str]
    dependencies: List[str]