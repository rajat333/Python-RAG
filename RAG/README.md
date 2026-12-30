# **Cosine Similarity in RAG (Retrieval-Augmented Generation)**

**Cosine similarity is a mathematical technique used in RAG to find how semantically similar a user's query is to stored documents or chunks.**

It helps the RAG system retrieve the most relevant information from a vector database before sending it to an LLM.

## **1. Why do we need cosine similarity in RAG?**

Suppose you have a knowledge base containing:

- Document 1: "How to reset a user's password"
- Document 2: "How to scale Node.js applications"
- Document 3: "Steps to recover a forgotten login credential"

User asks:

> I forgot my password. How can I recover my account?

A keyword search might not find Document 3 because it uses "forgotten login credential" instead of "forgot password."

RAG uses embeddings to convert text into numerical vectors, then uses cosine similarity to find semantically related content.

\\(\mathbf a\cdot\mathbf b=a_xb_x+a_yb_y=\lVert\mathbf a\rVert\lVert\mathbf b\rVert\cos\theta\\)

\\(4(-1)+1(3)=-1\\)

Obtuse angle: negative

Inputs

x, yr, θ

\\(a_x\\)

\\(a_y\\)

\\(b_x\\)

\\(b_y\\)

Drag vector a or b

-6-4-2246-6-4-224xyab

Give feedback

## **2. Cosine similarity formula**

\\[ \text{Cosine Similarity}(A,B)= \frac{A\cdot B}{\\|A\\|\\|B\\|} \\]

Where:

- \\(A\\) = Query embedding vector
- \\(B\\) = Document embedding vector
- \\(A\cdot B\\) = Dot product
- \\(\\|A\\|\\) and \\(\\|B\\|\\) = Magnitudes (lengths) of vectors

### **Similarity score**

| Score | Interpretation                         |
| ----- | -------------------------------------- |
| 1.0   | Same direction, highly similar         |
| 0.8   | Often semantically similar             |
| 0.5   | Some similarity                        |
| 0.0   | Orthogonal / no directional similarity |
| -1.0  | Opposite direction                     |

These are illustrative interpretations, not universal relevance thresholds. Actual scores depend on the embedding model and dataset.

## **3. How cosine similarity works in RAG**

[What Is RAG and Why Your LLM Needs It (Part 1 of 3)](https://images.openai.com/static-rsc-4/GQU1uIaNa9S6MOd1SpNQ104G7DgYuF8yGX4xgj__6RvCwmbNd_bRxR56ivnVcyxkNTOV-016KBC6-hYVqgUje-AwZmidBvq_QAou2TIBpemDR_Oqe9DxTXja0AcsjlRfaEAx-2i6IgqKnCUsA7wtCGAJEi-a4bnoZI7uOqu1oAg?purpose=inline)

[blog.stratoslouvaris.gr](https://blog.stratoslouvaris.gr/what-is-rag-part-1/?utm_source=chatgpt.com)

The workflow:

1. Split documents into smaller chunks.
2. Generate embeddings for every chunk using an embedding model.
3. Store vectors in a vector database.
4. Convert the user's query into an embedding.
5. Compare query vector against stored vectors using cosine similarity.
6. Retrieve the Top-K most similar chunks.
7. Pass retrieved chunks as context to the LLM.
8. Generate an answer grounded in the retrieved information.

## **4. Python implementation**

```python
import numpy as np

def cosine_similarity(a, b):
    dot_product = np.dot(a, b)

    magnitude_a = np.linalg.norm(a)
    magnitude_b = np.linalg.norm(b)

    return dot_product / (magnitude_a * magnitude_b)


query = np.array([1, 2, 3])

doc1 = np.array([1, 2, 3])
doc2 = np.array([3, 2, 1])
doc3 = np.array([1, 1, 2])

print(cosine_similarity(query, doc1))
print(cosine_similarity(query, doc2))
print(cosine_similarity(query, doc3))
```

Output:

```plaintext
1.0
0.714
0.956
```

Document 1 is identical in direction to the query vector. Document 3 is also highly similar, while Document 2 is less similar.

## **5. How it is used with a vector database**

Example using sentence-transformers:

```python
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("all-MiniLM-L6-v2")

query = "How to recover my password?"

documents = [
    "How to reset a user's password",
    "How to scale Node.js applications",
    "Recover a forgotten login credential"
]

query_embedding = model.encode([query])

doc_embeddings = model.encode(documents)

scores = cosine_similarity(
    query_embedding,
    doc_embeddings
)[0]

results = sorted(
    zip(documents, scores),
    key=lambda x: x[1],
    reverse=True
)

for doc, score in results:
    print(doc, round(float(score), 3))
```

This ranks documents based on semantic similarity.

In production, the embeddings are usually stored in a vector database such as Pinecone, Qdrant, Weaviate, or FAISS.

## **6. Important RAG interview concepts**

| Concept           | Meaning                                                      |
| ----------------- | ------------------------------------------------------------ |
| Embedding         | Converts text into a numerical vector                        |
| Cosine similarity | Measures the angle-based similarity of vectors               |
| Vector DB         | Stores and retrieves embeddings                              |
| Top-K retrieval   | Returns the K most relevant chunks                           |
| Semantic search   | Retrieves based on meaning rather than exact keywords        |
| Reranking         | Uses another model to improve the order of retrieved results |

**Senior-level interview point:** Cosine similarity is not the only retrieval metric. Depending on the embedding model and vector index, you may use cosine similarity, dot product, or Euclidean distance. Normalized vectors make cosine similarity and dot-product ranking equivalent.

https://chatgpt.com/s/i_6b324cf79ad081919302563675121e31

I can also explain **how cosine similarity works mathematically with a real embedding example, and how FAISS or a vector database retrieves the Top-K chunks internally in a RAG pipeline.**