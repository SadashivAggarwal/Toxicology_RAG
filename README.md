 # Toxicology Virtual Control Group RAG System

A Retrieval-Augmented Generation (RAG) system for answering questions about Virtual Control Groups in toxicology using PubMed literature.

## Features

- **Automated PubMed Data Collection**: Scrapes relevant toxicology literature
- **Vector Database**: ChromaDB for efficient similarity search
- **Intelligent Responses**: Context-aware answer generation
- **Web Interface**: Streamlit-based user-friendly interface
- **Source Attribution**: All responses include PMID citations

## System Architecture

1. **Data Collection** (`pubmed_scraper.py`): Retrieves abstracts from PubMed
2. **Vector Database** (`vector_db.py`): Creates embeddings and stores in ChromaDB
3. **RAG System** (`rag_system.py`): Retrieves relevant documents and generates responses
4. **Web Interface** (`streamlit_app.py`): User-friendly web application

## Installation

### Prerequisites
- Python 3.9+
- Git

### Setup Instructions

1. **Clone the repository:**

