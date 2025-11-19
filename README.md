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

### 1. Clone the Repository
```bash
git clone https://github.com/rkvermaa/clinical-rag-assistant.git
cd clinical-rag-assistant
```

### 2. Install Dependencies
```bash
uv sync
```

### 3. Get Gemini API Key
1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Click "Create API Key"
3. Copy your API key

### 4. Set Up Environment
```bash
cp .env.example .env
```

Edit the `.env` file and add your API key:
```
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-flash-latest
```

### 5. Run the Application
```bash
python run_app.py
```

Or alternatively:
```bash
.venv/bin/streamlit run src/ui/app.py
```

### 6. Open Browser
The app will automatically open at `http://localhost:8501`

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
