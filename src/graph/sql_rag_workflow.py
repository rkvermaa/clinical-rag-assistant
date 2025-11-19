"""
SQL-based RAG workflow for clinical data analysis
Simplified approach using SQL agent instead of embeddings
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from pydantic import BaseModel, Field
import sys

sys.path.append('.')

from src.agents.simple_sql_executor import execute_query as execute_sql_query
from src.models.gemini_model import get_gemini_model


# Structured output models
class QueryClassification(BaseModel):
    """Classification of user query type"""
    query_type: str = Field(description="Either 'DATABASE_QUERY' or 'GENERAL_QUERY'")


class GeneralResponse(BaseModel):
    """Structured response for general queries"""
    response: str = Field(description="The response text to the user's query")


# Define the state
class GraphState(TypedDict):
    """State passed between nodes"""
    user_query: str
    is_database_query: bool
    sql_result: str
    final_response: str


def route_query_node(state: GraphState) -> GraphState:
    """
    Node 1: Determine if query is database-related or general
    """
    print("\n[QUERY ROUTER] Analyzing query type...")

    user_query = state["user_query"]

    # Use LLM with structured output to classify query
    model = get_gemini_model(temperature=0)
    structured_model = model.with_structured_output(QueryClassification)

    classification_prompt = f"""You are a query classifier for a clinical health database system.

The database contains:
- Patient health metrics (age, BMI, blood pressure, smoking, stress, etc.)
- Physical activity data (daily step counts)

User Query: "{user_query}"

Classify this query:
- DATABASE_QUERY: Requires querying the clinical database (questions about patients, health metrics, activity data, statistics, comparisons)
- GENERAL_QUERY: General conversation, greetings, questions about system capabilities, or unrelated topics

Examples:
- "What is patient 5's age?" → DATABASE_QUERY
- "Average BMI of smokers?" → DATABASE_QUERY
- "Hello, how are you?" → GENERAL_QUERY
- "What can you do?" → GENERAL_QUERY
- "Tell me about the system" → GENERAL_QUERY"""

    try:
        result = structured_model.invoke(classification_prompt)
        classification = result.query_type.strip().upper()

        if "DATABASE" in classification:
            state["is_database_query"] = True
            print("→ Classified as DATABASE_QUERY")
        else:
            state["is_database_query"] = False
            print("→ Classified as GENERAL_QUERY")

    except Exception as e:
        print(f"Error in classification: {e}")
        # Default to general query on error
        state["is_database_query"] = False

    return state


def sql_query_node(state: GraphState) -> GraphState:
    """
    Node 2a: Use simple SQL executor to query database (for database queries)
    """
    print("\n[SQL EXECUTOR] Executing database query...")

    user_query = state["user_query"]

    try:
        result = execute_sql_query(user_query)
        state["sql_result"] = result
        print(f"SQL result obtained: {len(result)} chars")
    except Exception as e:
        state["sql_result"] = f"I encountered an error while querying the database: {str(e)}"
        print(f"Error: {e}")

    return state


def general_response_node(state: GraphState) -> GraphState:
    """
    Node 2b: Handle general queries (non-database)
    """
    print("\n[GENERAL AGENT] Generating general response...")

    user_query = state["user_query"]
    model = get_gemini_model(temperature=0.7)
    structured_model = model.with_structured_output(GeneralResponse)

    general_prompt = f"""You are a helpful clinical health data analysis assistant.

User Query: "{user_query}"

You have access to a clinical health database containing:
- Patient health metrics: demographics (age, sex), vitals (blood pressure, hemoglobin), lifestyle factors (smoking, stress, alcohol, salt intake, physical activity), and chronic conditions (kidney disease, thyroid disorders)
- Physical activity data: daily step counts over 10 days per patient
- 2,000 patients with comprehensive health records

Respond helpfully to the user's query. If they ask what you can do, explain your capabilities:
- Answer questions about specific patients
- Provide statistics and aggregations (averages, counts, comparisons)
- Find patients matching certain criteria
- Analyze relationships between health factors and activity levels
- Compare different patient groups

Keep your response concise, friendly, and informative."""

    try:
        result = structured_model.invoke(general_prompt)
        state["sql_result"] = result.response
        print(f"General response generated: {len(result.response)} chars")
    except Exception as e:
        state["sql_result"] = f"I'm a clinical health data assistant. I can help you analyze patient health data, answer questions about specific patients, and provide statistics about health metrics and physical activity. How can I help you today?"
        print(f"Error: {e}")

    return state


def format_response_node(state: GraphState) -> GraphState:
    """
    Node 3: Format final response
    """
    print("\n[RESPONSE FORMATTER] Formatting response...")

    # The SQL agent or general agent already provides formatted responses
    state["final_response"] = state["sql_result"]

    print(f"Response formatted: {len(state['final_response'])} chars")

    return state


def decide_query_type(state: GraphState) -> str:
    """
    Conditional edge: Route to SQL agent or general agent
    """
    if state["is_database_query"]:
        return "sql_query"
    else:
        return "general_response"


def create_sql_rag_graph():
    """Create and compile the SQL-based RAG workflow graph"""

    # Create graph
    workflow = StateGraph(GraphState)

    # Add nodes
    workflow.add_node("route_query", route_query_node)
    workflow.add_node("sql_query", sql_query_node)
    workflow.add_node("general_response", general_response_node)
    workflow.add_node("format_response", format_response_node)

    # Define edges
    workflow.set_entry_point("route_query")

    # Conditional routing based on query type
    workflow.add_conditional_edges(
        "route_query",
        decide_query_type,
        {
            "sql_query": "sql_query",
            "general_response": "general_response"
        }
    )

    # Both paths lead to format_response
    workflow.add_edge("sql_query", "format_response")
    workflow.add_edge("general_response", "format_response")
    workflow.add_edge("format_response", END)

    # Compile
    return workflow.compile()


def run_query(user_query: str) -> str:
    """
    Run a query through the SQL RAG pipeline

    Args:
        user_query: Natural language question

    Returns:
        Natural language answer
    """
    print(f"\n{'='*60}")
    print(f"USER QUERY: {user_query}")
    print(f"{'='*60}")

    # Create graph
    app = create_sql_rag_graph()

    # Initial state
    initial_state = {
        "user_query": user_query,
        "is_database_query": False,
        "sql_result": "",
        "final_response": ""
    }

    # Run the graph
    final_state = app.invoke(initial_state)

    print(f"\n{'='*60}")
    print(f"FINAL RESPONSE:")
    print(f"{'='*60}")
    print(final_state["final_response"])
    print(f"{'='*60}\n")

    return final_state["final_response"]


if __name__ == "__main__":
    print("SQL-based RAG Workflow Testing\n")

    # Test queries
    test_queries = [
        "Hello, what can you do?",
        "What is patient 1's age and BMI?",
        "What is the average BMI of patients who smoke?",
    ]

    for query in test_queries:
        response = run_query(query)
        print("\n" + "="*60 + "\n")
        input("Press Enter to continue to next query...")
