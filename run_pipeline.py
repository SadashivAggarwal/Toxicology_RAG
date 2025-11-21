import subprocess
import sys
import os

def run_data_collection():
    """Run PubMed data collection"""
    print("Step 1: Collecting data from PubMed...")
    subprocess.run([sys.executable, "pubmed_scraper.py"])

def run_vector_db_creation():
    """Create vector database"""
    print("Step 2: Creating vector database...")
    subprocess.run([sys.executable, "vector_db.py"])

def run_streamlit_app():
    """Launch Streamlit app"""
    print("Step 3: Launching web interface...")
    subprocess.run([sys.executable, "-m", "streamlit", "run", "streamlit_app.py"])

if __name__ == "__main__":
    print("Toxicology RAG System Setup")
    print("=" * 40)
    
    choice = input("Choose option:\n1. Full pipeline\n2. Data collection only\n3. Vector DB only\n4. Launch app\nEnter choice (1-4): ")
    
    if choice == "1":
        run_data_collection()
        run_vector_db_creation()
        run_streamlit_app()
    elif choice == "2":
        run_data_collection()
    elif choice == "3":
        run_vector_db_creation()
    elif choice == "4":
        run_streamlit_app()
    else:
        print("Invalid choice")
