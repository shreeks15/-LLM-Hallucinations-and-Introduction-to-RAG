
# ==========================================
# MODULE 04 - DAY 3
# DOCUMENT PROCESSING AND TEXT CHUNKING
# ==========================================

# Example 1: Create a document

print("EXAMPLE 1: DOCUMENT CREATION")

document = """
Python is a programming language.
Python is easy to learn.
Python is used in Artificial Intelligence.
Machine Learning is a branch of AI.
Deep Learning uses neural networks.
"""

print(document)


# Example 2: Clean the document

print("\nEXAMPLE 2: TEXT CLEANING")

clean_text = " ".join(document.split())

print(clean_text)


# Example 3: Fixed-size chunking

print("\nEXAMPLE 3: FIXED SIZE CHUNKING")

chunk_size = 50

chunks = []

for i in range(0, len(clean_text), chunk_size):

    chunk = clean_text[i:i + chunk_size]

    chunks.append(chunk)

for i, chunk in enumerate(chunks):

    print(f"\nChunk {i+1}:")
    print(chunk)


# Example 4: Overlapping chunking

print("\nEXAMPLE 4: OVERLAPPING CHUNKING")

chunk_size = 60
overlap = 15

chunks = []

start = 0

while start < len(clean_text):

    end = start + chunk_size

    chunk = clean_text[start:end]

    chunks.append(chunk)

    start += chunk_size - overlap

for i, chunk in enumerate(chunks):

    print(f"\nChunk {i+1}:")
    print(chunk)


# Example 5: Sentence-based chunking

print("\nEXAMPLE 5: SENTENCE CHUNKING")

sentences = document.strip().split(".")

sentences = [
    sentence.strip()
    for sentence in sentences
    if sentence.strip()
]

for i, sentence in enumerate(sentences):

    print(f"Sentence {i+1}: {sentence}")


# Example 6: Group sentences into chunks

print("\nEXAMPLE 6: GROUP SENTENCES")

sentences_per_chunk = 2

for i in range(0, len(sentences), sentences_per_chunk):

    chunk = sentences[i:i + sentences_per_chunk]

    print(f"\nChunk {i//sentences_per_chunk + 1}:")

    print(". ".join(chunk) + ".")


print("\nDAY 3 PRACTICE COMPLETED!")
