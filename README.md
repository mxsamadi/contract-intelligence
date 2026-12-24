# AI-Powered Contract Intelligence

A lightweight AI-powered contract intelligence system that combines
structured data processing, semantic search, and Retrieval-Augmented
Generation (RAG) to extract insights from contract data.

## Project Overview

This project implements a lightweight AI-powered contract intelligence system that allows users to retrieve information from contract data using natural language.

The pipeline starts by ingesting JSON data, standardizing company names, cleaning contract amounts, and storing structured records in a SQLite database.

For semantic search, OpenAI embeddings represent contract descriptions as numerical vectors, while cosine similarity ranks contracts based on their relevance to a user's question.

A Retrieval-Augmented Generation (RAG) pipeline retrieves the most relevant contracts and provides them to an LLM to generate context-based answers.

To improve performance, indexing is separated from retrieval by generating contract embeddings once and reusing them for subsequent queries. This reduces embedding API calls from six to one per question after initialization, an 83.3% reduction.

## Project Architecture

```mermaid
flowchart TD
    A["contracts.json<br/>Raw contract data"]
    B["Data Ingestion and Cleaning<br/>Python"]
    C["SQLite<br/>Structured data persistence"]
    D["SQL Queries<br/>Structured data retrieval"]
    E["Embedding Generation<br/>OpenAI"]
    F["In-Memory Vectors"]
    Q["User Question"]
    G["Semantic Search<br/>Query embedding + cosine similarity"]
    H["Top K Contracts"]
    I["Context Construction"]
    J["LLM Generation<br/>GPT-4o-mini"]
    K["Final Answer"]

    A --> B
    B --> C
    C --> D
    B --> E
    E --> F
    F --> G
    Q --> G
    G --> H
    H --> I
    I --> J
    J --> K
```

The architecture separates structured data storage from semantic
retrieval and answer generation. Contract embeddings are generated
once during initialization and reused for subsequent queries,
reducing redundant API calls and improving efficiency.

## Features

- JSON data ingestion and cleaning
- SQLite database integration
- NLP text preprocessing
- OpenAI text embeddings
- Cosine similarity and semantic search
- Retrieval-Augmented Generation (RAG)
- In-memory embedding optimization
- Response time measurement

## Architecture

JSON Data → Data Cleaning → SQLite Storage

Cleaned Contracts → Embeddings → Semantic Search → LLM → Answer

## Technical Design Decisions

### SQLite vs. Semantic Search

SQLite provides structured data storage and supports
deterministic operations such as filtering, aggregation,
and numerical calculations.

Semantic search uses text embeddings to retrieve contracts
based on meaning rather than exact keyword matches.

### Cosine Similarity

Cosine similarity measures the alignment between query
and contract embeddings, allowing contracts to be ranked
by semantic relevance.

### Retrieval-Augmented Generation (RAG)

The system retrieves the most relevant contracts and
provides them as context to an LLM, improving answer
relevance and reducing the risk of hallucinations.

### Embedding Optimization

Contract embeddings are generated once per program
execution and reused for subsequent queries.

This reduces embedding API calls per question from
six to one after initialization, an 83.3% reduction.

### Scalability

For larger datasets, the system could be extended with
persistent vector storage, batch embedding generation,
and approximate nearest neighbor search.

## Technologies

- Python
- NumPy
- SQLite
- OpenAI API
- python-dotenv
- Git and GitHub

## Installation

Clone the repository:

```bash
git clone https://github.com/mxsamadi/contract-intelligence.git
cd contract-intelligence
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file and add your OpenAI API key:

```text
OPENAI_API_KEY=your_api_key_here
```

Run the application:

```bash
python main.py
```

## Example

Question:
Which company provides cloud migration services?

Answer:
The company providing cloud migration services is CloudBridge.

## Performance Optimization

Contract embeddings are generated once per program execution
and reused during semantic search, reducing redundant API calls,
retrieval latency, and recurring API costs.

## Dataset

The project uses synthetic commercial technology contract data.
No confidential or proprietary information is included.

## Limitations

- Embeddings are stored in memory.
- Retrieval is limited to the top two matching contracts by default.
- The system is a prototype, not a production-grade application.
- OpenAI API usage may incur costs.

## Author

Max Samadi, Ph.D.