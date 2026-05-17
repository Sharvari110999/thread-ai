from backend.embeddings import generate_embedding
from backend.similarity import cosine_similarity


text1 = "Kubernetes costs"

text2 = "Kubernetes costs are still too high"

embedding1 = generate_embedding(text1)

embedding2 = generate_embedding(text2)

score = cosine_similarity(embedding1, embedding2)

print(score)