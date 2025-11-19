"""
Main entry point to run the Streamlit app
"""
import subprocess
import sys

if __name__ == "__main__":
    print("Starting Clinical RAG Assistant...")
    print("Opening browser at http://localhost:8501")
    subprocess.run([
        sys.executable, "-m", "streamlit", "run",
        "src/ui/app.py",
        "--server.port=8501"
    ])
