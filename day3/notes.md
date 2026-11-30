# Day 4 – Vector Databases and Document Retrieval

## 1. What is a Vector Database?

A Vector Database is a special type of database used to store and search numerical vectors called embeddings.

Embeddings represent the meaning of text, images, or other data in numerical form.

Example:

Text: Python is a programming language.

Embedding: [0.21, 0.45, 0.78, 0.12, ...]

A vector database stores these embeddings and helps find information based on meaning.

## 2. Why Do We Need Vector Databases?

Traditional databases mainly search using exact values or keywords.

Vector databases search for information based on semantic similarity (meaning).

Example:

Document: Python is used for software development.

User question: Which language is used to build applications?

Even though the exact words are different, a vector database can retrieve the relevant document because the meanings are similar.

## 3. Popular Vector Databases

1. ChromaDB – A simple vector database useful for learning and small projects.
2. FAISS – A library developed by Meta for efficient similarity search.
3. Pinecone – A managed vector database service.
4. Weaviate – An open-source vector database.

## 4. What is Similarity Search?

Similarity Search finds information that is most similar to a given query.

It compares the query embedding with stored document embeddings.

Example:

Stored documents:
- Python is a programming language.
- Machine Learning is a part of AI.
- Cricket is a popular sport.

User query: Tell me about AI.

The system retrieves the document about Machine Learning because it is related to AI.

## 5. What is Top-K Retrieval?

Top-K Retrieval means selecting the K most relevant results for a user query.

Example:

If K = 3, the system retrieves the three most relevant documents.

- Top 1 – Most relevant document.
- Top 2 – Second most relevant document.
- Top 3 – Third most relevant document.

## 6. What is Metadata?

Metadata means additional information about a document.

Example:

- Document: Python notes
- Topic: Programming
- Type: PDF

Metadata helps organize, filter, and manage documents.

## 7. What is Document Retrieval?

Document Retrieval is the process of finding relevant documents from stored information based on a user's question.

Steps:

1. User enters a question.
2. The question is converted into an embedding.
3. The vector database compares it with stored embeddings.
4. The most relevant documents are retrieved.
5. The retrieved information is provided to an LLM as context.

## 8. How Does a Vector Database Work in RAG?

RAG stands for Retrieval-Augmented Generation.

RAG workflow:

1. Upload documents such as PDF, Word, or text files
