from backend.rag import answer_meeting_query


query = "What infrastructure issues are recurring?"

response = answer_meeting_query(query)

print(response)