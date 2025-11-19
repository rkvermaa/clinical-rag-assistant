"""
SQL Agent for querying clinical database
"""
import sqlite3
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import create_sql_agent as langchain_create_sql_agent
import sys

sys.path.append('.')

from src.models.gemini_model import get_gemini_model


class ClinicalSQLAgent:
    """
    SQL Agent for clinical database queries
    """

    def __init__(self, db_path="data/clinical_data.db"):
        self.db_path = db_path
        self.db = SQLDatabase.from_uri(f"sqlite:///{db_path}")
        self.model = get_gemini_model(temperature=0)

        # Create agent with simplified approach
        self.agent = langchain_create_sql_agent(
            llm=self.model,
            db=self.db,
            verbose=True,
            handle_parsing_errors=True,
            max_iterations=10,
            top_k=10
        )

        # Table schema information for the agent
        self.schema_info = self._get_schema_info()

    def _get_schema_info(self):
        """Get detailed schema information"""
        return """
DATABASE SCHEMA:

Table: health_metrics (2000 patients)
Columns:
- Patient_Number: INTEGER - Unique patient ID
- Blood_Pressure_Abnormality: INTEGER - 0=Normal, 1=Abnormal
- Level_of_Hemoglobin: REAL - Hemoglobin in g/dl
- Genetic_Pedigree_Coefficient: REAL - Genetic risk (0-1)
- Age: INTEGER - Age in years
- BMI: REAL - Body Mass Index
- Sex: INTEGER - 0=Male, 1=Female
- Pregnancy: INTEGER - 0=No, 1=Yes
- Smoking: INTEGER - 0=No, 1=Yes
- salt_content_in_the_diet: REAL - mg/day
- alcohol_consumption_per_day: REAL - ml/day
- Level_of_Stress: INTEGER - 1=Low, 2=Normal, 3=High
- Chronic_kidney_disease: INTEGER - 0=No, 1=Yes
- Adrenal_and_thyroid_disorders: INTEGER - 0=No, 1=Yes

Table: physical_activity (20000 records, ~10 days per patient)
Columns:
- Patient_Number: INTEGER - Patient ID (FK to health_metrics)
- Day_Number: INTEGER - Day 1-10
- Physical_activity: REAL - Steps per day

JOIN: Use Patient_Number to join tables

COMMON QUERIES:
1. Single patient: SELECT * FROM health_metrics WHERE Patient_Number = X
2. With activity:
   SELECT h.*, AVG(p.Physical_activity) as avg_steps
   FROM health_metrics h
   LEFT JOIN physical_activity p ON h.Patient_Number = p.Patient_Number
   WHERE h.Patient_Number = X
   GROUP BY h.Patient_Number
3. Aggregate: SELECT AVG(BMI) FROM health_metrics WHERE Smoking = 1
4. Filter with activity:
   SELECT h.Patient_Number, h.Age, h.BMI, AVG(p.Physical_activity) as avg_steps
   FROM health_metrics h
   LEFT JOIN physical_activity p ON h.Patient_Number = p.Patient_Number
   WHERE h.Level_of_Stress = 3
   GROUP BY h.Patient_Number
   HAVING avg_steps < 5000
"""

    def query(self, question: str) -> str:
        """
        Query the database using natural language

        Args:
            question: Natural language question

        Returns:
            Answer as string
        """
        # Enhance question with schema context
        enhanced_prompt = f"""{self.schema_info}

USER QUESTION: {question}

Instructions:
- Write SQL queries to answer the question
- Use appropriate JOINs when both health and activity data are needed
- Use AVG() for physical activity aggregation
- Handle NULL values appropriately
- Provide clear, concise answers based on query results
- Remember: Sex 0=Male, 1=Female; Stress 1=Low, 2=Normal, 3=High; BP_Abnormality 0=Normal, 1=Abnormal
"""

        try:
            response = self.agent.invoke({"input": enhanced_prompt})
            return response.get("output", "Could not generate response")
        except Exception as e:
            return f"Error querying database: {str(e)}"

    def execute_sql(self, sql: str):
        """
        Execute raw SQL query (for testing)

        Args:
            sql: SQL query string

        Returns:
            Query results
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(sql)
        results = cursor.fetchall()
        conn.close()
        return results

    def get_table_info(self):
        """Get database table information"""
        return self.db.get_table_info()


def create_sql_agent(db_path="data/clinical_data.db"):
    """
    Factory function to create SQL agent

    Args:
        db_path: Path to SQLite database

    Returns:
        ClinicalSQLAgent instance
    """
    return ClinicalSQLAgent(db_path)


if __name__ == "__main__":
    print("Initializing SQL Agent...\n")

    # Create agent
    agent = create_sql_agent()

    print("="*80)
    print("DATABASE INFO:")
    print("="*80)
    print(agent.get_table_info())

    # Test queries
    test_queries = [
        "What is patient 5's age and BMI?",
        "What is the average BMI of patients who smoke?",
    ]

    print("\n" + "="*80)
    print("TESTING SQL AGENT")
    print("="*80)

    for query in test_queries:
        print(f"\n{'='*80}")
        print(f"QUERY: {query}")
        print(f"{'='*80}")

        response = agent.query(query)
        print(f"\nRESPONSE:\n{response}")
        print(f"\n{'='*80}\n")
