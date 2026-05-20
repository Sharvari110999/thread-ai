from backend.vector_store import search_similar_meetings
from backend.llm import query_llm


def answer_meeting_query(query: str):

    retrieved_memories = search_similar_meetings(query)

    context = ""

    for memory in retrieved_memories:

        context += memory["document"]
        context += "\n\n"

    prompt = f"""
You are an AI organizational memory assistant.

Use the retrieved meeting memories below
to answer the user's question.

Retrieved Memories:
{context}

User Question:
{query}

Provide a concise organizational answer.
"""

    response = query_llm(prompt)

    return response