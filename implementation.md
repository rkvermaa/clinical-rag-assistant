# Clinical RAG Assistant - Implementation Tracker

## Project Overview
A GenAI-powered Clinical RAG (Retrieval Augmented Generation) system that provides health insights and recommendations by dynamically joining and analyzing patient health data.

**Key Features:**
- Model-agnostic design (currently using Gemini API)
- LangGraph-based RAG pipeline
- Dynamic data joining (no pre-consolidation)
- Web interface for user queries
- Evaluation metrics for response quality

---

## Project Structure
```
clinical-rag-assistant/
├── data/                      # Patient datasets (CSV files)
├── src/                       # Source code
│   ├── data/                  # Data loading and preprocessing
│   ├── graph/                 # LangGraph workflow
│   ├── agents/                # RAG agents and tools
│   ├── models/                # Model wrapper (Gemini)
│   ├── evaluation/            # Metrics and evaluation
│   └── ui/                    # Web interface
├── tests/                     # Unit and integration tests
├── config/                    # Configuration files
├── .env                       # Environment variables (not in git)
├── implementation.md          # THIS FILE - main tracker
└── pyproject.toml            # UV dependencies
```

---

## Datasets

### Dataset 1: Patient Health Metrics (N=2000)
**Variables (14 columns):**
- Patient_Number (ID)
- Blood_Pressure_Abnormality (0=Normal, 1=Abnormal)
- Level_of_Hemoglobin (g/dl)
- Genetic_Pedigree_Coefficient (0-1, disease occurrence in family)
- Age, BMI, Sex (0=Male, 1=Female)
- Pregnancy (0=No, 1=Yes)
- Smoking (0=No, 1=Yes)
- salt_content_in_the_diet (mg/day)
- alcohol_consumption_per_day (ml/day)
- Level_of_Stress (1=Low, 2=Normal, 3=High)
- Chronic_kidney_disease (0=No, 1=Yes)
- Adrenal_and_thyroid_disorders (0=No, 1=Yes)

### Dataset 2: Physical Activity (N=20,000)
**Variables (3 columns):**
- Patient_Number (ID)
- Day_Number (1-10)
- Physical_activity (steps/day)

**Note:** Missing values present in both datasets

---

## Technical Architecture

### Tech Stack
- **Language:** Python 3.11+
- **Package Manager:** UV
- **LLM:** Gemini API (model-agnostic design)
- **Framework:** LangGraph for workflow orchestration
- **Vector Store:** (TBD - Chroma/FAISS)
- **Web UI:** (TBD - Streamlit/Gradio/Flask)
- **Data Processing:** pandas, numpy
- **Evaluation:** (TBD - custom metrics)

### RAG Pipeline Components
1. **Data Ingestion:** Load and validate CSV files
2. **Data Preprocessing:** Handle missing values, feature engineering
3. **Dynamic Join:** On-the-fly data merging based on query needs
4. **Retrieval:** Context-aware data retrieval
5. **Generation:** LLM-powered response generation
6. **Evaluation:** Quality metrics and validation

---

## Implementation Status

### ✅ COMPLETED

#### Phase 0: Project Setup
- [x] UV project initialized
- [x] .gitignore created (excludes build artifacts, models, vector stores, .env)
- [x] implementation.md created (this file)
- [x] Project structure planned

---

### 🔄 IN PROGRESS

#### Phase 1: Environment Setup
- [ ] Add dependencies to pyproject.toml
- [ ] Create .env.example template
- [ ] Set up project folder structure

---

### 📋 TODO

#### Phase 2: Data Understanding & Preprocessing
- [ ] Load datasets and perform EDA
- [ ] Handle missing values
- [ ] Create data statistics summary
- [ ] Implement data validation
- [ ] Create data loading utilities

#### Phase 3: LangGraph RAG Pipeline
- [ ] Design state graph for RAG workflow
- [ ] Implement query analyzer node
- [ ] Implement dynamic data join node
- [ ] Implement retrieval node
- [ ] Implement LLM generation node
- [ ] Connect nodes with conditional edges
- [ ] Test end-to-end workflow

#### Phase 4: Model Integration (Gemini)
- [ ] Create model wrapper for Gemini API
- [ ] Implement prompt templates
- [ ] Add error handling and retries
- [ ] Test model responses

#### Phase 5: Evaluation Framework
- [ ] Define evaluation metrics (accuracy, relevance, coherence)
- [ ] Implement automated evaluation
- [ ] Create test query dataset
- [ ] Run baseline evaluation

#### Phase 6: Web Interface
- [ ] Choose framework (Streamlit/Gradio/Flask)
- [ ] Build query input interface
- [ ] Display responses with formatting
- [ ] Add example queries
- [ ] Deploy locally

#### Phase 7: Documentation & Testing
- [ ] Write setup instructions
- [ ] Add code comments
- [ ] Create unit tests
- [ ] Integration testing
- [ ] Prepare demo queries for validation

---

## Design Decisions

### Why LangGraph?
- Provides state management for complex RAG workflows
- Easy to visualize and debug agent interactions
- Supports conditional routing for dynamic data joining
- Model-agnostic design

### Why Dynamic Joining?
- Requirement from problem statement
- More flexible for different query types
- Reduces memory footprint
- Allows for partial data loading

### Data Privacy Considerations
- Use local/private LLM deployment option if needed
- No patient data sent for model training
- Implement data anonymization if required
- Gemini API used with proper data handling policies

---

## Challenges & Solutions

### Challenge 1: Missing Values in Datasets
- **Issue:** Both datasets have missing values
- **Solution:** (TBD - imputation strategy based on EDA)

### Challenge 2: Dynamic Join Logic
- **Issue:** Need to join datasets based on query context
- **Solution:** (TBD - LangGraph routing logic)

---

## Running the Project

### Setup
```bash
# Clone repository
git clone https://github.com/rkvermaa/clinical-rag-assistant.git
cd clinical-rag-assistant

# Install dependencies with UV
uv sync

# Set up environment variables
cp .env.example .env
# Add your GEMINI_API_KEY to .env
```

### Usage
```bash
# (TBD - will be updated once implementation progresses)
```

---

## Evaluation Metrics
(TBD - will define specific metrics)

---

## Notes
- Keep this file updated as the single source of truth
- No additional markdown files unless absolutely necessary
- All build artifacts in .gitignore
- Only project-relevant files in git repository

---

**Last Updated:** 2025-11-19
**Status:** Setup Phase
