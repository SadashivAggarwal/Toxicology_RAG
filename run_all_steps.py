"""
EXECUTABLE Toxicology RAG System Setup Script
This script actually RUNS the commands (not just prints them)
Run sections by uncommenting and executing

Author: [Your Name]
Date: November 2025
Purpose: FDA ORISE Training - Toxicology RAG System
"""

import os
import sys
import subprocess
import pandas as pd

# =============================================================================
# STEP 1: Check and Setup Environment
# =============================================================================

def check_virtual_environment():
    """Check if virtual environment is active"""
    venv_active = sys.prefix != sys.base_prefix
    if venv_active:
        print("✅ Virtual environment is active")
        return True
    else:
        print("❌ Virtual environment NOT active")
        print("🔧 Run this in terminal: venv\\Scripts\\activate.bat")
        return False

def install_requirements():
    """Install all required packages"""
    try:
        print("Installing required packages...")
        subprocess.run([sys.executable, "-m", "pip", "install", 
                       "biopython", "sentence-transformers", "chromadb", 
                       "pandas", "numpy", "requests", "beautifulsoup4", 
                       "streamlit", "python-dotenv", "tqdm"], check=True)
        print("✅ All packages installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Installation failed: {e}")
        return False

def test_imports():
    """Test if all required libraries are available"""
    try:
        import pandas as pd
        import chromadb
        from sentence_transformers import SentenceTransformer
        from Bio import Entrez
        import streamlit as st
        import requests
        print("✅ All libraries imported successfully!")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def create_requirements_file():
    """Create requirements.txt file"""
    try:
        result = subprocess.run([sys.executable, "-m", "pip", "freeze"], 
                              capture_output=True, text=True, check=True)
        with open('requirements.txt', 'w') as f:
            f.write(result.stdout)
        print("✅ requirements.txt created")
        return True
    except Exception as e:
        print(f"❌ Failed to create requirements.txt: {e}")
        return False

# =============================================================================
# STEP 2: Run PubMed Data Collection
# =============================================================================

def run_pubmed_scraper():
    """Execute PubMed data collection"""
    try:
        print("🔍 Starting PubMed data collection...")
        print("This will take 2-5 minutes...")
        
        # Run the pubmed_scraper.py file
        result = subprocess.run([sys.executable, "pubmed_scraper.py"], 
                              capture_output=True, text=True, check=True)
        
        print("✅ PubMed data collection completed!")
        print(result.stdout)
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ PubMed scraper failed: {e}")
        print(f"Error output: {e.stderr}")
        return False
    except FileNotFoundError:
        print("❌ pubmed_scraper.py file not found!")
        return False

def check_data_file():
    """Check if data collection was successful"""
    if os.path.exists('toxicology_abstracts.csv'):
        df = pd.read_csv('toxicology_abstracts.csv')
        print(f"✅ Data file exists: {len(df)} abstracts collected")
        print(f"📋 Columns: {list(df.columns)}")
        return True
    else:
        print("❌ Data file not found!")
        return False

# =============================================================================
# STEP 3: Create Vector Database
# =============================================================================

def run_vector_database():
    """Execute vector database creation"""
    try:
        print("🧠 Creating vector database...")
        print("This will take 3-10 minutes (downloading models and creating embeddings)...")
        
        # Run the vector_db.py file
        result = subprocess.run([sys.executable, "vector_db.py"], 
                              capture_output=True, text=True, check=True)
        
        print("✅ Vector database created successfully!")
        print(result.stdout)
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Vector database creation failed: {e}")
        print(f"Error output: {e.stderr}")
        return False
    except FileNotFoundError:
        print("❌ vector_db.py file not found!")
        return False

def check_vector_database():
    """Check if vector database was created"""
    if os.path.exists('chroma_db'):
        print("✅ Vector database folder exists")
        try:
            # Test the database
            from vector_db import ToxicologyVectorDB
            db = ToxicologyVectorDB()
            results = db.search("virtual control group", n_results=2)
            print(f"✅ Database test successful - found {len(results['documents'][0])} results")
            return True
        except Exception as e:
            print(f"❌ Database test failed: {e}")
            return False
    else:
        print("❌ Vector database folder not found!")
        return False

# =============================================================================
# STEP 4: Test RAG System
# =============================================================================

def run_rag_system():
    """Execute RAG system test"""
    try:
        print("🤖 Testing RAG system...")
        
        # Run the rag_system.py file
        result = subprocess.run([sys.executable, "rag_system.py"], 
                              capture_output=True, text=True, check=True)
        
        print("✅ RAG system test completed!")
        print(result.stdout)
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ RAG system test failed: {e}")
        print(f"Error output: {e.stderr}")
        return False
    except FileNotFoundError:
        print("❌ rag_system.py file not found!")
        return False

def test_single_query():
    """Test RAG system with a single query"""
    try:
        from rag_system import ToxicologyRAG
        
        print("🔍 Testing single query...")
        rag = ToxicologyRAG()
        
        query = "What is a virtual control group in toxicology?"
        result = rag.query(query, n_results=3)
        
        print(f"Query: {query}")
        print(f"Response length: {len(result['response'])} characters")
        print(f"Sources found: {len(result['sources'])}")
        print("\nFirst 300 characters of response:")
        print(result['response'][:300] + "...")
        
        return True
        
    except Exception as e:
        print(f"❌ Single query test failed: {e}")
        return False

# =============================================================================
# STEP 5: Launch Streamlit (Instructions Only)
# =============================================================================

def launch_streamlit():
    """Launch Streamlit web interface"""
    print("🌐 To launch Streamlit web interface:")
    print("Run this command in a NEW terminal window:")
    print("streamlit run streamlit_app.py")
    print("\nThis will:")
    print("- Start web server on http://localhost:8501")
    print("- Open your browser automatically")
    print("- Keep the terminal open while using the app")
    print("- Press Ctrl+C to stop the server")

def test_streamlit_components():
    """Test if Streamlit components work"""
    try:
        import streamlit as st
        from rag_system import ToxicologyRAG
        
        print("🧪 Testing Streamlit components...")
        rag = ToxicologyRAG()
        result = rag.query("What are regulatory considerations?")
        sources_df = pd.DataFrame(result['sources'])
        
        print(f"✅ Streamlit components working")
        print(f"📊 Sources DataFrame: {sources_df.shape}")
        return True
        
    except Exception as e:
        print(f"❌ Streamlit test failed: {e}")
        return False

# =============================================================================
# STEP 6: Git Setup (Executable Commands)
# =============================================================================

def initialize_git():
    """Initialize Git repository"""
    try:
        subprocess.run(["git", "init"], check=True, cwd=".")
        print("✅ Git repository initialized")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Git init failed: {e}")
        return False
    except FileNotFoundError:
        print("❌ Git not found! Install Git first.")
        return False

def configure_git(name="Your Name", email="your.email@fda.hhs.gov"):
    """Configure Git user information"""
    try:
        subprocess.run(["git", "config", "user.name", name], check=True)
        subprocess.run(["git", "config", "user.email", email], check=True)
        print(f"✅ Git configured for {name} <{email}>")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Git config failed: {e}")
        return False

def create_gitignore():
    """Create .gitignore file"""
    gitignore_content = """# Virtual environment
venv/
__pycache__/
*.pyc

# Vector database (large files)
chroma_db/

# AI tools
.ai-workbench/

# OS files
.DS_Store
Thumbs.db

# IDE files
.vscode/
.idea/

# Logs
*.log

# Environment variables
.env
"""
    try:
        with open('.gitignore', 'w') as f:
            f.write(gitignore_content)
        print("✅ .gitignore file created")
        return True
    except Exception as e:
        print(f"❌ Failed to create .gitignore: {e}")
        return False

def add_and_commit():
    """Add all files and create initial commit"""
    try:
        subprocess.run(["git", "add", "."], check=True)
        subprocess.run(["git", "commit", "-m", "Initial commit: Toxicology RAG system with PubMed integration"], check=True)
        print("✅ Files added and committed to Git")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Git add/commit failed: {e}")
        return False

def setup_github_remote(username, repo_name="toxicology-rag"):
    """Setup GitHub remote (repository must exist on GitHub first!)"""
    try:
        remote_url = f"https://github.com/{username}/{repo_name}.git"
        subprocess.run(["git", "remote", "add", "origin", remote_url], check=True)
        subprocess.run(["git", "branch", "-M", "main"], check=True)
        print(f"✅ GitHub remote configured: {remote_url}")
        print("⚠️  Make sure you've created the repository on GitHub first!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ GitHub remote setup failed: {e}")
        return False

def push_to_github():
    """Push to GitHub"""
    try:
        subprocess.run(["git", "push", "-u", "origin", "main"], check=True)
        print("✅ Code pushed to GitHub successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ GitHub push failed: {e}")
        print("Make sure:")
        print("1. Repository exists on GitHub")
        print("2. You have push permissions")
        print("3. You're authenticated with GitHub")
        return False

# =============================================================================
# STEP 7: Complete System Test
# =============================================================================

def full_system_test():
    """Test the entire system end-to-end"""
    print("🧪 Running complete system test...")
    
    tests_passed = 0
    total_tests = 5
    
    # Test 1: Virtual environment
    if check_virtual_environment():
        tests_passed += 1
    
    # Test 2: Data file
    if check_data_file():
        tests_passed += 1
    
    # Test 3: Vector database
    if check_vector_database():
        tests_passed += 1
    
    # Test 4: RAG system
    if test_single_query():
        tests_passed += 1
    
    # Test 5: Streamlit components
    if test_streamlit_components():
        tests_passed += 1
    
    print(f"\n📊 SYSTEM TEST RESULTS: {tests_passed}/{total_tests} tests passed")
    
    if tests_passed == total_tests:
        print("🎉 ALL TESTS PASSED! Your RAG system is fully functional!")
        print("\n🚀 NEXT STEPS:")
        print("1. Launch web interface: streamlit run streamlit_app.py")
        print("2. Upload to GitHub using the Git functions above")
    else:
        print("⚠️  Some tests failed. Check the errors above.")
    
    return tests_passed == total_tests

# =============================================================================
# MAIN EXECUTION FUNCTIONS
# =============================================================================

def run_complete_setup():
    """Run the complete setup process"""
    print("🧬 STARTING COMPLETE TOXICOLOGY RAG SYSTEM SETUP")
    print("="*60)
    
    # Step 1: Environment check
    print("\n📋 STEP 1: Environment Setup")
    if not check_virtual_environment():
        print("❌ Setup failed: Virtual environment not active")
        return False
    
    if not test_imports():
        print("Installing missing packages...")
        if not install_requirements():
            return False
    
    create_requirements_file()
    
    # Step 2: Data collection
    print("\n📋 STEP 2: Data Collection")
    if not check_data_file():
        if not run_pubmed_scraper():
            return False
    else:
        print("✅ Data file already exists, skipping collection")
    
    # Step 3: Vector database
    print("\n📋 STEP 3: Vector Database")
    if not check_vector_database():
        if not run_vector_database():
            return False
    else:
        print("✅ Vector database already exists, skipping creation")
    
    # Step 4: RAG system test
    print("\n📋 STEP 4: RAG System Test")
    if not test_single_query():
        return False
    
    # Step 5: Final test
    print("\n📋 STEP 5: Complete System Test")
    if full_system_test():
        print("\n🎉 SETUP COMPLETED SUCCESSFULLY!")
        print("Your Toxicology RAG system is ready to use!")
        return True
    else:
        print("\n❌ Setup incomplete. Check errors above.")
        return False

def run_git_setup(username, name="Your Name", email="your.email@fda.hhs.gov"):
    """Run complete Git setup"""
    print("📋 STARTING GIT SETUP")
    print("="*40)
    
    # Create .gitignore
    create_gitignore()
    
    # Initialize Git
    if not initialize_git():
        return False
    
    # Configure Git
    if not configure_git(name, email):
        return False
    
    # Add and commit
    if not add_and_commit():
        return False
    
    # Setup GitHub remote
    if not setup_github_remote(username):
        return False
    
    print("\n✅ Git setup complete!")
    print("🌐 Now create the repository on GitHub.com, then run:")
    print("push_to_github()")
    
    return True

# =============================================================================
# QUICK COMMANDS
# =============================================================================

def show_status():
    """Show current project status"""
    print("="*60)
    print("📊 PROJECT STATUS")
    print("="*60)
    
    # Check environment
    venv_status = "✅ Active" if check_virtual_environment() else "❌ Inactive"
    print(f"Virtual Environment: {venv_status}")
    
    # Check files
    files = {
        'Data File': 'toxicology_abstracts.csv',
        'Vector DB': 'chroma_db',
        'Requirements': 'requirements.txt',
        'README': 'README.md',
        'GitIgnore': '.gitignore'
    }
    
    for name, file in files.items():
        exists = "✅" if os.path.exists(file) else "❌"
        print(f"{name}: {exists}")
    
    # Test imports
    import_status = "✅ Working" if test_imports() else "❌ Failed"
    print(f"Library Imports: {import_status}")

# =============================================================================
# USAGE EXAMPLES
# =============================================================================

if __name__ == "__main__":
    print("🧬 TOXICOLOGY RAG SYSTEM - EXECUTABLE SETUP")
    print("="*60)
    print("Available functions:")
    print("1. run_complete_setup() - Run entire setup process")
    print("2. show_status() - Check current status")
    print("3. run_git_setup('your_github_username') - Setup Git")
    print("4. Individual functions for each step")
    print("="*60)
    
    # Uncomment to run automatically:
    # run_complete_setup()
    
    # Or run individual steps:
    # show_status()
    # run_pubmed_scraper()
    # run_vector_database()
    # test_single_query()
    # run_git_setup('your_github_username', 'Your Name', 'your.email@fda.hhs.gov')
