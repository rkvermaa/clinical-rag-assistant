"""
Setup SQLite database with patient health and activity data
"""
import sqlite3
import pandas as pd
import os
import sys

sys.path.append('.')


def create_database(db_path="data/clinical_data.db"):
    """
    Create SQLite database and load CSV data into tables
    """
    # Remove existing database if it exists
    if os.path.exists(db_path):
        print(f"Removing existing database at {db_path}")
        os.remove(db_path)

    # Create connection
    conn = sqlite3.connect(db_path)
    print(f"Created database at {db_path}")

    # Load CSV files
    print("\nLoading CSV files...")
    health_df = pd.read_csv("data/dataset_1.csv")
    activity_df = pd.read_csv("data/dataset_2.csv")

    print(f"Health data: {health_df.shape[0]} rows, {health_df.shape[1]} columns")
    print(f"Activity data: {activity_df.shape[0]} rows, {activity_df.shape[1]} columns")

    # Create health_metrics table
    print("\nCreating health_metrics table...")
    health_df.to_sql('health_metrics', conn, if_exists='replace', index=False)

    # Create physical_activity table
    print("Creating physical_activity table...")
    activity_df.to_sql('physical_activity', conn, if_exists='replace', index=False)

    # Create indexes for faster queries
    print("\nCreating indexes...")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_health_patient
        ON health_metrics(Patient_Number)
    """)

    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_activity_patient
        ON physical_activity(Patient_Number)
    """)

    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_activity_day
        ON physical_activity(Day_Number)
    """)

    conn.commit()

    # Verify tables
    print("\nVerifying tables...")
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = cursor.fetchall()
    print(f"Tables created: {[t[0] for t in tables]}")

    # Show table schemas
    print("\n" + "="*80)
    print("HEALTH_METRICS TABLE SCHEMA:")
    print("="*80)
    cursor.execute("PRAGMA table_info(health_metrics)")
    columns = cursor.fetchall()
    for col in columns:
        print(f"  {col[1]}: {col[2]}")

    print("\n" + "="*80)
    print("PHYSICAL_ACTIVITY TABLE SCHEMA:")
    print("="*80)
    cursor.execute("PRAGMA table_info(physical_activity)")
    columns = cursor.fetchall()
    for col in columns:
        print(f"  {col[1]}: {col[2]}")

    # Show sample data
    print("\n" + "="*80)
    print("SAMPLE DATA - health_metrics (first 3 rows):")
    print("="*80)
    cursor.execute("SELECT * FROM health_metrics LIMIT 3")
    rows = cursor.fetchall()
    for row in rows:
        print(row)

    print("\n" + "="*80)
    print("SAMPLE DATA - physical_activity (first 10 rows):")
    print("="*80)
    cursor.execute("SELECT * FROM physical_activity LIMIT 10")
    rows = cursor.fetchall()
    for row in rows:
        print(row)

    # Test join query
    print("\n" + "="*80)
    print("TEST QUERY - Patient 1 with average activity:")
    print("="*80)
    cursor.execute("""
        SELECT
            h.*,
            AVG(p.Physical_activity) as avg_steps,
            COUNT(p.Day_Number) as days_recorded
        FROM health_metrics h
        LEFT JOIN physical_activity p ON h.Patient_Number = p.Patient_Number
        WHERE h.Patient_Number = 1
        GROUP BY h.Patient_Number
    """)
    result = cursor.fetchone()
    print(result)

    conn.close()
    print(f"\n✓ Database setup complete: {db_path}")
    return db_path


def get_table_info():
    """
    Get detailed information about tables for SQL agent
    """
    return {
        "health_metrics": {
            "description": "Patient health metrics and demographics",
            "columns": {
                "Patient_Number": "INTEGER - Unique patient identifier (PRIMARY KEY)",
                "Blood_Pressure_Abnormality": "INTEGER - 0=Normal, 1=Abnormal",
                "Level_of_Hemoglobin": "REAL - Hemoglobin level in g/dl",
                "Genetic_Pedigree_Coefficient": "REAL - Disease occurrence in family (0-1)",
                "Age": "INTEGER - Patient age in years",
                "BMI": "REAL - Body Mass Index",
                "Sex": "INTEGER - 0=Male, 1=Female",
                "Pregnancy": "INTEGER - 0=No, 1=Yes",
                "Smoking": "INTEGER - 0=No, 1=Yes",
                "salt_content_in_the_diet": "REAL - mg/day",
                "alcohol_consumption_per_day": "REAL - ml/day",
                "Level_of_Stress": "INTEGER - 1=Low, 2=Normal, 3=High",
                "Chronic_kidney_disease": "INTEGER - 0=No, 1=Yes",
                "Adrenal_and_thyroid_disorders": "INTEGER - 0=No, 1=Yes"
            },
            "row_count": 2000
        },
        "physical_activity": {
            "description": "Daily physical activity data (steps per day)",
            "columns": {
                "Patient_Number": "INTEGER - Patient identifier (FOREIGN KEY to health_metrics)",
                "Day_Number": "INTEGER - Day number (1-10)",
                "Physical_activity": "REAL - Steps per day"
            },
            "row_count": 20000,
            "note": "Each patient has up to 10 days of activity data"
        },
        "join_relationship": {
            "description": "Join tables on Patient_Number",
            "sql_example": """
                SELECT h.*, AVG(p.Physical_activity) as avg_steps
                FROM health_metrics h
                LEFT JOIN physical_activity p ON h.Patient_Number = p.Patient_Number
                WHERE h.Patient_Number = 5
                GROUP BY h.Patient_Number
            """
        }
    }


if __name__ == "__main__":
    # Setup database
    db_path = create_database()

    print("\n" + "="*80)
    print("DATABASE INFO FOR SQL AGENT:")
    print("="*80)
    import json
    info = get_table_info()
    print(json.dumps(info, indent=2))
