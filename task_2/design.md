# DESIGN.md — Legal Document RAG System

## 1. Overview

This system is a Retrieval-Augmented Generation (RAG) based Question Answering system built for legal documents. It enables users to query multiple PDFs and receive precise, citation-backed answers.

The architecture follows a standard pipeline:

```
PDFs → Load → Chunk → Embed → Vector Store → Retrieve → LLM → Answer + Citations
```

The system ensures grounded responses by strictly relying on retrieved document context.

---

## 2. Chunking Strategy

### Approach Used:

* `RecursiveCharacterTextSplitter`
* Chunk Size: **1000 characters**
* Overlap: **200 characters**
* Separators: `["\n\n", "\n"]`

### Why this strategy?

* **Paragraph-aware splitting**: Prioritizes logical breaks (paragraphs → lines), preserving semantic meaning.
* **Controlled chunk size**: Ensures chunks are small enough for accurate retrieval but large enough to retain context.
* **Overlap (200)**: Prevents loss of context across chunk boundaries, which is critical in legal text where clauses span multiple lines.

### Trade-offs:

* Character-based splitting may not fully respect legal clause boundaries.
* However, it is simple, fast, and effective for initial implementation.

---

## 3. Embedding Model Choice

### Model Used:

* `models/gemini-embedding-001`

### Why this model?

* Native integration with Google ecosystem (used alongside Gemini LLM).
* Strong semantic understanding for natural language queries.
* Efficient for moderate-scale datasets.

### Trade-offs:

* Not specialized for legal domain embeddings.
* Could be improved with domain-specific embeddings (e.g., Legal-BERT variants).

---

## 4. Vector Store Choice

### Vector DB:

* **FAISS (Facebook AI Similarity Search)**

### Why FAISS?

* Fast in-memory similarity search.
* Easy to integrate and persist locally.
* No external dependencies (good for local/offline systems).

### Implementation Details:

* Each ingestion creates a new vector store
* Stored locally using a randomly generated directory name

### Trade-offs:

* Not distributed (limited scalability)
* No built-in filtering or metadata querying like Pinecone/Weaviate

---

## 5. Retrieval Strategy

### Method:

* `similarity search`
* Top-K = **8 documents**

### Why this strategy?

* Simple and effective baseline
* Retrieves most semantically relevant chunks

### Observations:

* K=8 balances recall and noise
* Ensures enough context for LLM without overwhelming it

### Limitations:

* No re-ranking
* No hybrid search (keyword + semantic)
* No metadata filtering

---

## 6. Prompting & Answer Generation

### LLM Used:

* `models/gemini-2.5-flash`
* Temperature = 0 (deterministic output)

### Prompt Design:

* Strong system prompt enforcing:

  * Context-only answering
  * Mandatory citations
  * No hallucination
  * Legal-safe responses

### Context Injection:

* Retrieved documents are passed as `{context}` into prompt

### Strength:

* Ensures grounded, citation-based responses

---

## 7. Hallucination Mitigation Strategy

The system uses multiple layers of defense:

### 1. Prompt-level control

* Explicit instruction: *“Only use provided context”*
* Refusal when answer not found

### 2. Retrieval grounding

* Answers are based only on retrieved chunks

### 3. Temperature = 0

* Reduces randomness

### 4. Citation enforcement

* Forces model to justify answers

### Remaining risks:

* If retrieval fails → incorrect answer possible
* Model may still infer slightly beyond context

---

## 8. Metadata Handling

Current system:

* Uses default metadata from `PyPDFLoader` (source, page)

Limitations:

* Metadata not normalized
* No section-level tagging

Future improvements:

* Add:

  * Clause names
  * Section titles
  * Document type

---

## 9. Scalability (50,000 Documents)

### Current limitations:

* FAISS is local and memory-bound
* Linear scaling issues with large datasets
* No distributed indexing

### Required upgrades:

#### 1. Vector Database

Replace FAISS with:

* Pinecone / Weaviate / Milvus

#### 2. Chunking Optimization

* Use semantic chunking instead of fixed size
* Reduce total number of chunks

#### 3. Retrieval Optimization

* Add:

  * Hybrid search (BM25 + embeddings)
  * Re-ranking (cross-encoder)

#### 4. Metadata Filtering

* Filter by:

  * Document type
  * Jurisdiction
  * Date

#### 5. Caching Layer

* Cache frequent queries

#### 6. Batch Processing

* Parallel ingestion pipeline

---

## 10. Future Improvements

* Add **re-ranking layer** for better precision
* Introduce **structured outputs (JSON)**
* Implement **streaming responses**
* Add **UI with highlighted citations**
* Introduce **document summarization layer**
* Enable **multi-turn reasoning with memory pruning**

---

## 11. Conclusion

This system implements a clean and functional RAG pipeline suitable for small-to-medium scale legal document QA.

Strengths:

* Simple and effective architecture
* Strong prompt engineering
* Citation-aware responses

Limitations:

* Basic retrieval strategy
* Limited scalability
* Minimal metadata usage

With enhancements in retrieval, metadata, and infrastructure, this system can scale into a production-grade legal AI assistant.
