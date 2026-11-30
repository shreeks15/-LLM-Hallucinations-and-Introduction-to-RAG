# Day 2 – Embeddings and Semantic Similarity

## 1. What are Embeddings?

Embeddings are numerical representations of text, images, or other data.

They convert words or sentences into numbers (vectors) so that computers can understand their meaning and relationships.

**Example:**

Sentence 1: I love programming.

Sentence 2: I enjoy coding.

Both sentences have different words but similar meanings. Their embeddings will generally be close to each other in vector space.

**Uses of Embeddings:**
- Semantic search
- Chatbots
- Recommendation systems
- Document search
- Question answering
- RAG applications

## 2. What is a Vector?

A vector is a list of numbers used to represent information mathematically.

**Example:**

```python
vector = [0.25, 0.45, 0.78, 0.12]
print(vector)
```

Output:

```text
[0.25, 0.45, 0.78, 0.12]
```

An embedding model converts text into vectors automatically.

## 3. What is Semantic Similarity?

Semantic similarity measures how closely two sentences or pieces of text are related in meaning.

**Example:**

Sentence 1: I love Python.

Sentence 2: I enjoy programming in Python.

These sentences have similar meanings.

Sentence 3: The weather is cold today.

This sentence has a different meaning.

Semantic similarity helps AI understand meaning instead of just matching exact words.

## 4. What is Cosine Similarity?

Cosine similarity is a mathematical technique used to measure the similarity between two vectors.

It calculates the angle between two vectors.

**Formula:**

Cosine Similarity = (A · B) / (||A|| × ||B||)

Where:

- A = First vector
- B = Second vector
- A · B = Dot product
- ||A|| = Magnitude of vector A
- ||B|| = Magnitude of vector B

**Cosine Similarity Values:**

| Value | Meaning |
|---|---|
| +1 | Same direction |
| 0 | Perpendicular vectors |
| -1 | Opposite direction |

For many text embedding models, higher cosine similarity indicates greater semantic similarity.

## 5. How Embeddings Work in RAG

Embeddings play an important role in Retrieval-Augmented Generation.

Steps:

1. Collect documents.
2. Convert document text into embeddings.
3. Store embeddings in a vector database.
4. Convert the user's question into an embedding.
5. Compare question embeddings with document embeddings
