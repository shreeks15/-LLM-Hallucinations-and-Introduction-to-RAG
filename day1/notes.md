
# Day 1 – LLM Hallucinations and Introduction to RAG

## 1. What is an LLM?

LLM stands for **Large Language Model**.

A Large Language Model is an Artificial Intelligence model trained on large amounts of text data. It understands human language and generates responses based on the input given by users.

**Examples:**
- ChatGPT
- Google Gemini
- Claude
- Llama

**Applications of LLM:**
- Answering questions
- Text generation
- Language translation
- Summarization
- Chatbots
- Code generation

## 2. What is LLM Hallucination?

LLM hallucination occurs when an AI model generates incorrect, misleading, or fabricated information but presents it as if it were correct.

**Example:**

Question: Who invented Python?

Correct Answer: Guido van Rossum.

Hallucinated Answer: James Gosling invented Python.

The AI generates an incorrect answer with confidence.

## 3. Causes of LLM Hallucination

The main causes of hallucinations are:

1. **Lack of information:** The model may not have sufficient information to answer a question.
2. **Outdated knowledge:** The model may generate answers using old information.
3. **Ambiguous questions:** Unclear questions can lead to incorrect answers.
4. **Incorrect assumptions:** The model may make assumptions without proper evidence.
5. **Lack of context:** The model may not receive enough relevant information.

## 4. What is RAG?

RAG stands for **Retrieval-Augmented Generation**.

RAG is a technique that combines information retrieval with Large Language Models (LLMs) to generate more accurate and context-based answers.

Instead of depending only on the knowledge learned during training, RAG retrieves relevant information from external documents or databases and provides it to the LLM.

**Example:**

Suppose we upload a college notes PDF and ask:

"What is Machine Learning?"

The RAG system searches the PDF, retrieves relevant information, and uses an LLM to generate an answer based on the retrieved content.

## 5. RAG Workflow

RAG works through the following steps:

1. **User Question:** The user enters a question.
2. **Retrieval:** The system searches external documents or databases for relevant information.
3. **Context Extraction:** Relevant information is collected from the documents.
4. **LLM Processing:** The retrieved information is passed to the LLM.
5. **Answer Generation:** The LLM generates an answer using the retrieved context.
6. **Final Answer:** The system provides the response to the user.

**RAG Workflow:**

User Question → Retrieval → Relevant Context → LLM → Final Answer

## 6. Difference Between Normal LLM and RAG

| Normal LLM | RAG |
|---|---|
| Uses knowledge learned during training. | Uses retrieved external information along with LLM knowledge. |
| May not know updated information. | Can access updated external documents. |
| May generate hallucinations. | Helps reduce hallucinations. |
| Does not require document retrieval. | Uses a retrieval process. |
| Answers based on its learned knowledge and prompt. | Answers using retrieved context and prompt. |

## 7. Advantages of RAG

1. **Improved Accuracy:** Provides answers based on relevant retrieved information.
2. **Reduced Hallucination:** Helps reduce incorrect or fabricated answers.
3. **Updated Information:** Can use recently updated documents and databases.
4. **Domain-Specific Answers:** Can answer questions using company documents, college notes, research papers, etc.
5. **No Full Model Retraining:** External knowledge can be updated without retraining the entire LLM.
6. **Better Context:** Provides relevant information to the LLM before generating answers.

## 8. Limitations of RAG

1. **Retrieval Errors:** The system may retrieve irrelevant information.
2. **Data Quality:** Incorrect documents can produce incorrect answers.
3. **Processing Time:** Retrieval adds extra processing steps.
4. **Storage Requirements:** Large document collections require storage and management.
5. **Complexity:** Building and maintaining a RAG system requires multiple components.
6. **Hallucinations Can Still Occur:** RAG does not guarantee 100% accurate answers.

## 9. Conclusion

Retrieval-Augmented Generation (RAG) is an important technique in Generative AI. It connects Large Language Models with external knowledge sources to generate more relevant and context-based answers. RAG helps reduce hallucinations, improves access to updated information, and supports applications such as document-based question-answering systems and intelligent chatbots.

## 10. Key Terms Learned

- LLM – Large Language Model
- RAG – Retrieval-Augmented Generation
- Hallucination – Incorrect or fabricated AI-generated information
- Retrieval – Searching for relevant information
- Context – Information provided to the LLM
- Generation – Producing an answer using the LLM
