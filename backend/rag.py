from backend.vector_store import search_similar_meetings
from backend.llm import query_llm


SIMILARITY_THRESHOLD = -0.2


def answer_meeting_query(query: str, chat_history):

    retrieved_memories = search_similar_meetings(query)

    filtered_memories = []

    for memory in retrieved_memories:

        if memory["similarity_score"] > SIMILARITY_THRESHOLD:

            filtered_memories.append(memory)

    context = ""

    for memory in filtered_memories:

        context += f"""
Meeting Memory:
{memory["document"]}

Source:
{memory["metadata"]["meeting_id"]}

"""

    conversation_context = ""

    for user_msg, assistant_msg in chat_history:

        conversation_context += f"""
User: {user_msg}
Assistant: {assistant_msg}
"""

    prompt = f"""
You are an AI organizational memory assistant.

You help teams:
- track recurring blockers
- understand decisions
- identify discussed solutions
- monitor unresolved issues

Use BOTH:
1. retrieved organizational memories
2. previous conversation history

If no relevant memory exists,
say that clearly.

Conversation History:
{conversation_context}

Retrieved Meeting Memories:
{context}

Current User Question:
{query}

Provide a grounded organizational answer.
"""

    response = query_llm(prompt)

    return response