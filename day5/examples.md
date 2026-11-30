
# DAY 5 - SIMPLE RAG APPLICATION

import os
import chromadb
from sentence_transformers import SentenceTransformer
from google import genai

# 1. Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# 2. Create sample documents
documents = [
    "Python is a popular programming language.",
    "Machine Learning is a branch of Artificial Intelligence.",
    "Deep Learning uses artificial neural networks.",
    "RAG stands for Retrieval-Augmented Generation.",
    "Data Science uses statistics, programming and data analysis."
]

# 3. Convert documents into embeddings
embeddings = model.encode(documents).tolist()

# 4. Create a ChromaDB collection
db = chromadb.Client()

collection = db.create_collection(
    name="day5_rag_documents",
    metadata={"hnsw:space": "cosine"}
)

# 5. Store documents and embeddings
collection.add(
    ids=["doc1", "doc2", "doc3", "doc4", "doc5"],
    documents=documents,
    embeddings=embeddings
)

# 6. Get the user's question
question = input("Ask a question: ")

# 7. Convert the question into an embedding
query_embedding = model.encode([question]).tolist()

# 8. Retrieve relevant document chunks
results = collection.query(
    query_embeddings=query_embedding,
    n_results=3
)

retrieved_docs = results["documents"][0]

# 9. Create context from retrieved documents
context = "\n".join(retrieved_docs)

print("\nRetrieved Context:")
print(context)

# 10. Send context and question to the LLM
# Set GEMINI_API_KEY as an environment variable first.
if not os.getenv("GEMINI_API_KEY"):
    raise ValueError("Please set your GEMINI_API_KEY environment variable.")

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

prompt = f"""
Answer the question using only the context below.

If the answer is not available in the context,
say: "I could not find this information in the documents."

Context:
{context}

Question:
{question}

Answer:
"""

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt
)

print("\nRAG Answer:")
print(response.text)
