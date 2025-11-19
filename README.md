# Clinical RAG Assistant

A GenAI-powered Clinical RAG (Retrieval Augmented Generation) system for health data analysis and recommendations.

## Features

- Dynamic data joining from multiple health datasets
- LangGraph-based RAG workflow
- Model-agnostic design (Gemini API)
- Web interface for natural language queries
- Evaluation metrics for response quality

## Quick Start

```bash
# Install dependencies
uv sync

# Set up environment
cp .env.example .env
# Add your GEMINI_API_KEY to .env

# Run the application
streamlit run src/ui/app.py
```

## Project Structure

See `implementation.md` for detailed project tracking and documentation.

## Datasets

- Dataset 1: Patient health metrics (2000 patients, 14 variables)
- Dataset 2: Physical activity tracking (20,000 records, 10 days)

## Tech Stack

- Python 3.11+
- LangGraph & LangChain
- Gemini API
- Streamlit
- ChromaDB

---

For detailed implementation status and instructions, refer to `implementation.md`
