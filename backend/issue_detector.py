from backend.embeddings import generate_embedding
from backend.similarity import cosine_similarity


SIMILARITY_THRESHOLD = 0.75


def detect_repeated_blockers(meetings):

    blocker_memory = []

    repeated_issues = []

    for meeting in meetings:

        blockers = meeting["analysis"]["blockers"]

        for blocker in blockers:

            current_embedding = generate_embedding(blocker)

            found_similar = False

            for stored_issue in blocker_memory:

                similarity_score = cosine_similarity(
                    current_embedding,
                    stored_issue["embedding"]
                )

                if similarity_score >= SIMILARITY_THRESHOLD:

                    stored_issue["count"] += 1

                    stored_issue["related_issues"].append(blocker)

                    found_similar = True

                    break

            if not found_similar:

                blocker_memory.append({
                    "issue": blocker,
                    "embedding": current_embedding,
                    "count": 1,
                    "related_issues": []
                })

    for issue in blocker_memory:

        if issue["count"] > 1:

            repeated_issues.append({
                "issue": issue["issue"],
                "count": issue["count"],
                "related_issues": issue["related_issues"]
            })

    return repeated_issues