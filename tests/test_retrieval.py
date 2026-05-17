from backend.vector_store import search_similar_meetings


results = search_similar_meetings(
    "Infrastructure costs are too expensive"
)

print(results)