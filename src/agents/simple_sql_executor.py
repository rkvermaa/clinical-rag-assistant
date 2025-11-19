"""
Simple SQL executor without agent complexity
Directly converts natural language to SQL using structured output
"""
import sqlite3
from pydantic import BaseModel, Field
import sys

sys.path.append('.')

from src.models.gemini_model import get_gemini_model


class SQLQuery(BaseModel):
    """Structured SQL query output"""
    sql: str = Field(description="The SQL query to execute")
    explanation: str = Field(description="Brief explanation of what the query does")


def execute_query(user_question: str, db_path="data/clinical_data.db") -> str:
    """
    Convert natural language to SQL and execute it

    Args:
        user_question: Natural language question
        db_path: Path to SQLite database

    Returns:
        Natural language answer
    """
    # Get SQL query from LLM
    model = get_gemini_model(temperature=0)
    structured_model = model.with_structured_output(SQLQuery)

    sql_prompt = f"""Generate a SQL query to answer this question about a clinical health database.

DATABASE SCHEMA:

Table: health_metrics (2000 patients)
- Patient_Number: INTEGER (PRIMARY KEY)
- Blood_Pressure_Abnormality: INTEGER (0=Normal, 1=Abnormal)
- Level_of_Hemoglobin: REAL (g/dl)
- Genetic_Pedigree_Coefficient: REAL (0-1)
- Age: INTEGER
- BMI: REAL
- Sex: INTEGER (0=Male, 1=Female)
- Pregnancy: INTEGER (0=No, 1=Yes)
- Smoking: INTEGER (0=No, 1=Yes)
- salt_content_in_the_diet: REAL (mg/day)
- alcohol_consumption_per_day: REAL (ml/day)
- Level_of_Stress: INTEGER (1=Low, 2=Normal, 3=High)
- Chronic_kidney_disease: INTEGER (0=No, 1=Yes)
- Adrenal_and_thyroid_disorders: INTEGER (0=No, 1=Yes)

Table: physical_activity (20000 records)
- Patient_Number: INTEGER (FK)
- Day_Number: INTEGER (1-10)
- Physical_activity: REAL (steps/day)

USER QUESTION: {user_question}

Generate the SQL query. Use JOINs when needed. For activity data, use AVG() and GROUP BY.

Examples:
- "Patient 5's age and BMI" → SELECT Age, BMI FROM health_metrics WHERE Patient_Number = 5
- "Average BMI of smokers" → SELECT AVG(BMI) FROM health_metrics WHERE Smoking = 1
- "Patient 1 with activity" → SELECT h.*, AVG(p.Physical_activity) as avg_steps FROM health_metrics h LEFT JOIN physical_activity p ON h.Patient_Number = p.Patient_Number WHERE h.Patient_Number = 1 GROUP BY h.Patient_Number"""

    try:
        # Get SQL query
        result = structured_model.invoke(sql_prompt)
        sql_query = result.sql.strip()

        print(f"Generated SQL: {sql_query}")

        # Execute SQL
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute(sql_query)
        rows = cursor.fetchall()
        column_names = [description[0] for description in cursor.description]
        conn.close()

        # Format results
        if not rows:
            return "No results found for your query."

        # Convert to natural language
        return format_results(user_question, rows, column_names, sql_query)

    except Exception as e:
        return f"Error executing query: {str(e)}"


def format_results(question: str, rows, columns, sql_query: str) -> str:
    """Format SQL results into natural language"""

    # Simple formatting based on result size
    if len(rows) == 1 and len(rows[0]) <= 3:
        # Single row, few columns - direct answer
        parts = []
        for col, val in zip(columns, rows[0]):
            if val is not None:
                parts.append(f"{col}: {val}")
        return ", ".join(parts)

    elif len(rows) == 1:
        # Single row, many columns - formatted list
        result = []
        for col, val in zip(columns, rows[0]):
            if val is not None and col != 'Patient_Number':
                result.append(f"- **{col}**: {val}")
        return "\n".join(result)

    elif len(columns) == 1:
        # Single column aggregate
        return f"Result: {rows[0][0]}"

    else:
        # Multiple rows - table format
        result = [f"Found {len(rows)} results:\n"]
        for i, row in enumerate(rows[:10], 1):  # Limit to 10 rows
            row_parts = []
            for col, val in zip(columns, row):
                if val is not None:
                    row_parts.append(f"{col}={val}")
            result.append(f"{i}. {', '.join(row_parts)}")

        if len(rows) > 10:
            result.append(f"\n... and {len(rows) - 10} more results")

        return "\n".join(result)


if __name__ == "__main__":
    # Test
    test_questions = [
        "What is patient 5's age and BMI?",
        "What is the average BMI of patients who smoke?",
    ]

    for q in test_questions:
        print(f"\nQ: {q}")
        answer = execute_query(q)
        print(f"A: {answer}\n")
