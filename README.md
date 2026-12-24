# AI-Powered Contract Intelligence

A lightweight AI-powered contract intelligence system that combines
structured data processing, semantic search, and Retrieval-Augmented
Generation (RAG) to extract insights from contract data.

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