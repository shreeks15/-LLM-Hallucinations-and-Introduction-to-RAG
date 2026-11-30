
# ==========================================
# MODULE 04 - DAY 1
# LLM Hallucinations and Introduction to RAG
# ==========================================

# Example 1: Understanding LLM

print("EXAMPLE 1: LARGE LANGUAGE MODEL")

llm_name = "ChatGPT"

print("AI Model:", llm_name)
print("LLM stands for Large Language Model")


# Example 2: Understanding Hallucination

print("\nEXAMPLE 2: LLM HALLUCINATION")

question = "Who invented Python?"

correct_answer = "Guido van Rossum"
wrong_answer = "James Gosling"

print("Question:", question)
print("Correct Answer:", correct_answer)
print("Incorrect AI Answer:", wrong_answer)

print("Hallucination means generating incorrect information.")


# Example 3: Creating a Knowledge Base

print("\nEXAMPLE 3: KNOWLEDGE BASE")

documents = [
    "Python was created by Guido van Rossum.",
    "Machine Learning is a branch of Artificial Intelligence.",
    "RAG stands for Retrieval-Augmented Generation.",
    "Deep Learning uses neural networks.",
    "NLP stands for Natural Language Processing."
]

for doc in documents:
    print("-", doc)


# Example 4: Simple Document Retrieval

print("\nEXAMPLE 4: DOCUMENT RETRIEVAL")

question = "What is RAG?"

for doc in documents:

    if "RAG" in doc:
        print("Retrieved Information:", doc)


# Example 5: Search Using User Input

print("\nEXAMPLE 5: SEARCH DOCUMENTS")

search_word = input("Enter a keyword to search: ")

found = False

for doc in documents:

    if search_word.lower() in doc.lower():

        print("Found:", doc)
        found = True

if not found:
    print("No matching information found.")


# Example 6: Simple RAG Simulation

print("\nEXAMPLE 6: SIMPLE RAG SYSTEM")

question = input("Ask a question: ")

retrieved_context = []

for doc in documents:

    words = question.lower().split()

    if any(word in doc.lower() for word in words):
        retrieved_context.append(doc)

if retrieved_context:

    print("\nRetrieved Context:")

    for context in retrieved_context:
        print(context)

    print("\nGenerated Answer (retrieved context):")
    print("Based on the available documents:")
    print(" ".join(retrieved_context))

else:
    print("No relevant context found.")

print("\nDAY 1 PRACTICE COMPLETED!")
