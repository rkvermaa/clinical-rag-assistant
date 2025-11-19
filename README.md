# Clinical RAG Assistant

A GenAI-powered Clinical RAG (Retrieval Augmented Generation) system for health data analysis and recommendations.

## Features

- **SQL Agent**: Converts natural language to SQL queries automatically
- **SQLite Database**: Structured storage with optimized joins
- **LangGraph Workflow**: Simplified workflow with SQL agent integration
- **Model-Agnostic Design**: Currently using Gemini Flash
- **Web Interface**: Streamlit UI for natural language queries
- **Simple & Fast**: Direct SQL queries, no embedding overhead

## Quick Start

### 1. Install Dependencies
```bash
uv sync
```

### 2. Set Up Environment
```bash
cp .env.example .env
# Edit .env and add your GEMINI_API_KEY
```

### 3. Run the Application
(Database is created automatically on first run)

**Option A: Using Streamlit directly**
```bash
.venv/bin/streamlit run src/ui/app.py
```

**Option B: Using run script**
```bash
.venv/bin/python run_app.py
```

### 4. Open Browser
Navigate to `http://localhost:8501`

**Note:** The SQLite database will be automatically created from CSV files on the first run. This is a one-time setup that takes a few seconds.

## Example Queries

- "What is patient 5's age and BMI?"
- "What is the average BMI of patients who smoke?"
- "Show me patients with high stress levels"
- "Find patients with abnormal blood pressure and low activity"

## Project Structure

```
├── data/                       # CSV datasets
├── config/                     # Schema and reference values
├── src/
│   ├── data_processing/       # Data loading (procedural)
│   │   ├── load_data.py       # Simple data functions
│   │   └── schema_utils.py    # Schema helpers
│   ├── models/                # Gemini integration
│   │   └── gemini_model.py    # Model wrapper
│   ├── graph/                 # LangGraph workflow
│   │   └── rag_workflow.py    # Multi-agent RAG pipeline
│   ├── ui/                    # Streamlit interface
│   │   └── app.py             # Web UI
│   └── evaluation/            # Metrics
│       └── metrics.py         # Evaluation functions
├── run_app.py                 # Main entry point
└── README.md                  # This file
```

## How It Works

### SQL-Based RAG Workflow

```
User Query → SQL Agent → Generate SQL → Execute Query → Format Response → Answer
```

1. **SQL Agent**: Converts natural language to SQL queries using LangChain
2. **Query Execution**: Runs SQL against SQLite database (with dynamic joins)
3. **Response Formatting**: Uses Gemini to create natural language answer from results

## Datasets

**Dataset 1: Health Metrics (N=2000)**
- Patient demographics, vitals, lifestyle factors
- 14 variables including BP, hemoglobin, BMI, smoking, stress, etc.

**Dataset 2: Physical Activity (N=20,000)**
- Daily step counts over 10 days per patient
- Automatically aggregated when needed

## Tech Stack

- **Python** 3.11+
- **UV** - Package management
- **LangGraph** - Agent workflow orchestration
- **LangChain** - LLM framework
- **Gemini Flash** - LLM (model-agnostic design)
- **Streamlit** - Web UI
- **Pandas** - Data processing

## Testing

Test database directly (no API calls):
```bash
.venv/bin/python test_database.py
```

Test SQL agent (requires API):
```bash
.venv/bin/python src/agents/sql_agent.py
```

Test full workflow:
```bash
.venv/bin/python src/graph/sql_rag_workflow.py
```

---

**Note**:
- Check `SQL_IMPLEMENTATION.md` for detailed SQL agent implementation guide
- Check `implementation.md` for detailed development tracking (not in git)
