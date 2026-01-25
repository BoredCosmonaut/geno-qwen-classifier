# Gene Knowledge Engine
### Retrieval-Augmented AI for Gene Function Interpretation

---

##  Overview

**Gene Knowledge Engine** is a **retrieval-augmented generation (RAG)** system designed to explore and explain the biological roles of genes involved in **DNA repair pathways**.

It combines:
- **Semantic search** over gene annotations  
- **Transformer-based embeddings**
- **Large Language Models (LLMs)** for scientific explanation

The goal is to enable **interpretable, grounded AI reasoning** over genomic data for research and educational use.

---

##  Data Sources

Gene annotations are derived from **public biomedical databases** such as:

- **NCBI Gene**
- **Gene Ontology (GO)** (future)
- **Pathway databases** (planned)

Raw data files are **excluded from version control** and must be downloaded locally.

> **Note:** This project does *not* use proprietary or clinical datasets.

---

## System Architecture

The system follows a **three-stage pipeline**:

### 1️ Preprocessing
- Parses raw gene annotation files
- Normalizes fields into structured JSON

### 2️ Semantic Indexing
- Gene descriptions are embedded using a **sentence-transformer**
- Embeddings are indexed using **FAISS** for fast similarity search

### 3️ Retrieval-Augmented Explanation
- User query retrieves relevant genes
- Retrieved context is passed to an LLM
- LLM generates a **scientifically grounded explanation**

