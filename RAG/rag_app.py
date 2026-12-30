
import numpy as np

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from openai import OpenAI


# ==========================================
# 1. KNOWLEDGE BASE
# ==========================================

documents = [
    """
    Python is a high-level programming language.
    It supports object-oriented, procedural, and functional programming.
    Python is widely used in AI, machine learning, automation, and APIs.
    """,

    """
    FastAPI is a modern Python framework for building APIs.
    It supports asynchronous programming and automatic API documentation.
    FastAPI uses Pydantic for data validation.
    """,

    """
    RAG stands for Retrieval Augmented Generation.
    RAG retrieves relevant information from external documents
    and provides it as context to a Large Language Model.
    This helps LLMs answer questions using private knowledge bases.
    """,

    """
    Embeddings represent text as numerical vectors.
    Similar text generally produces vectors that are close in
    embedding space.
    Cosine similarity is commonly used to compare embeddings.
    """,

    """
    Vector databases store embeddings and support similarity search.
    Examples include FAISS, Pinecone, Qdrant, and Weaviate.
    They help retrieve relevant document chunks efficiently.
    """
]


# ==========================================
# 2. DOCUMENT CHUNKING
# ==========================================

def chunk_documents(documents, chunk_size=40, overlap=10):
    chunks = []

    for document in documents:
        words = document.split()

        start = 0

        while start < len(words):
            end = start + chunk_size

            chunk = " ".join(words[start:end])

            chunks.append(chunk)

            start += chunk_size - overlap

    return chunks


chunks = chunk_documents(documents)

print("\nDocument Chunks:")

for i, chunk in enumerate(chunks):
    print(f"Chunk {i}: {chunk}")


# ==========================================
# 3. GENERATE EMBEDDINGS
# ==========================================

model = SentenceTransformer("all-MiniLM-L6-v2")

chunk_embeddings = model.encode(
    chunks,
    convert_to_numpy=True,
    normalize_embeddings=True
)

print("\nEmbedding Shape:")
print(chunk_embeddings.shape)


# ==========================================
# 4. RETRIEVE TOP-K DOCUMENTS
# ==========================================

def retrieve(query, top_k=3):

    query_embedding = model.encode(
        [query],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    scores = cosine_similarity(
        query_embedding,
        chunk_embeddings
    )[0]

    top_indices = np.argsort(scores)[::-1][:top_k]

    results = []

    for index in top_indices:
        results.append({
            "chunk": chunks[index],
            "score": float(scores[index])
        })

    return results


# ==========================================
# 5. BUILD CONTEXT
# ==========================================

def build_context(results):
    print("\nBuilding Context from Retrieved Chunks:")
    context = ""

    for result in results:
        context += result["chunk"] + "\n\n"

    return context


# ==========================================
# 6. GENERATE LLM RESPONSE
# ==========================================

client = OpenAI()


def generate_answer(query, context):

    print("\nGenerating Answer using LLM:")
    prompt = f"""
    You are a helpful AI assistant.

    Answer the user's question using ONLY the
    provided context.

    If the answer is not present in the context,
    say that you do not have enough information.

    Context:
    {context}

    User Question:
    {query}
    """

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    return response.output_text


# ==========================================
# 7. COMPLETE RAG PIPELINE
# ==========================================

def rag_pipeline(query):

    print("\nUser Question:")
    print(query)

    # Step 1: Retrieve relevant chunks
    results = retrieve(query, top_k=3)

    print("\nRetrieved Documents:")

    for result in results:
        print("\nSimilarity:", round(result["score"], 4))
        print(result["chunk"])

    # Step 2: Build context
    context = build_context(results)

    # Step 3: Generate answer using LLM
    answer = generate_answer(query, context)

    print("\nLLM Answer:")
    print(answer)

    return answer


# ==========================================
# 8. RUN APPLICATION
# ==========================================

if __name__ == "__main__":

    query = "What is RAG and how does it use embeddings?"

    rag_pipeline(query)
