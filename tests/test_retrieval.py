# from backend.vector_store import search_similar_meetings


# results = search_similar_meetings(
#     "Infrastructure costs are too expensive"
# )

# print(results)

from backend.vector_store import search_similar_meetings


query = "Infrastructure costs are increasing"

results = search_similar_meetings(query)

for result in results:

    print(result)