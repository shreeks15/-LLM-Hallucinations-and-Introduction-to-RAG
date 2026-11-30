
# ==========================================
# MODULE 04 - DAY 2
# EMBEDDINGS AND SEMANTIC SIMILARITY
# ==========================================

# Step 1: Import libraries

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Step 2: Load embedding model

model = SentenceTransformer("all-MiniLM-L6-v2")

# Step 3: Create sentences

sentences = [
    "I love learning Python",
    "I enjoy programming in Python",
    "The weather is very cold today"
]

# Step 4: Convert sentences into embeddings

embeddings = model.encode(sentences)

print("Sentence Embeddings:")
print(embeddings)

# Step 5: Calculate cosine similarity

similarity = cosine_similarity(embeddings)

print("\nSimilarity Matrix:")

for row in similarity:
    print(row)

# Step 6: Compare two sentences

score = cosine_similarity(
    [embeddings[0]],
    [embeddings[1]]
)[0][0]

print("\nSimilarity between sentence 1 and 2:")
print(round(float(score), 4))

# Step 7: Display result

if score > 0.7:
    print("These sentences are highly similar.")
elif score > 0.4:
    print("These sentences are moderately similar.")
else:
    print("These sentences are not very similar.")
