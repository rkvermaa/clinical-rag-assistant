"""
Main entry point to run the Streamlit app
"""
import subprocess
import sys
import os

def check_and_setup_database():
    """Check if database exists, create it if not"""
    db_path = "data/clinical_data.db"

    if not os.path.exists(db_path):
        print("⚠️  Database not found. Creating database from CSV files...")
        print("This is a one-time setup. Please wait...")

        try:
            # Import and run database setup
            from src.data_processing.setup_database import create_database
            create_database(db_path)
            print("✅ Database created successfully!\n")
        except Exception as e:
            print(f"❌ Error creating database: {e}")
            print("\nPlease run manually: python src/data_processing/setup_database.py")
            sys.exit(1)
    else:
        print("✅ Database found at data/clinical_data.db")


if __name__ == "__main__":
    print("Starting Clinical RAG Assistant...\n")

    # Check and setup database if needed
    check_and_setup_database()

    print("\nLaunching Streamlit app...")
    print("Opening browser at http://localhost:8501\n")

    subprocess.run([
        sys.executable, "-m", "streamlit", "run",
        "src/ui/app.py",
        "--server.port=8501"
    ])
