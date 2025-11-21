import chromadb
from sentence_transformers import SentenceTransformer
import pandas as pd
from typing import List, Dict
import uuid

class ToxicologyVectorDB:
    def __init__(self, db_path="./chroma_db"):
        self.client = chromadb.PersistentClient(path=db_path)
        self.collection = self.client.get_or_create_collection(
            name="toxicology_papers",
            metadata={"hnsw:space": "cosine"}
        )
        
        # Load embedding model
        print("Loading embedding model...")
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        
    def add_documents(self, abstracts_df: pd.DataFrame):
        """Add documents to vector database"""
        documents = []
        metadatas = []
        ids = []
        
        for _, row in abstracts_df.iterrows():
            # Combine title and abstract for better context
            full_text = f"Title: {row['title']}\n\nAbstract: {row['abstract']}"
            
            documents.append(full_text)
            metadatas.append({
                'pmid': row['pmid'],
                'title': row['title'],
                'publication_date': str(row['publication_date']),
                'journal': row['journal']
            })
            ids.append(str(uuid.uuid4()))
        
        # Generate embeddings
        print("Generating embeddings...")
        embeddings = self.model.encode(documents, show_progress_bar=True)
        
        # Add to collection
        print("Adding to vector database...")
        self.collection.add(
            documents=documents,
            metadatas=metadatas,
            embeddings=embeddings.tolist(),
            ids=ids
        )
        
        print(f"Added {len(documents)} documents to vector database")
    
    def search(self, query: str, n_results: int = 5) -> Dict:
        """Search for relevant documents"""
        query_embedding = self.model.encode([query])
        
        results = self.collection.query(
            query_embeddings=query_embedding.tolist(),
            n_results=n_results,
            include=['documents', 'metadatas', 'distances']
        )
        
        return results

# Usage
if __name__ == "__main__":
    # Load the scraped data
    df = pd.read_csv('toxicology_abstracts.csv')
    
    # Create vector database
    vector_db = ToxicologyVectorDB()
    vector_db.add_documents(df)
    
    # Test search
    results = vector_db.search("virtual control group methodology in toxicology studies")
    print("Search results:")
    for i, doc in enumerate(results['documents'][0]):
        print(f"\n{i+1}. PMID: {results['metadatas'][0][i]['pmid']}")
        print(f"Distance: {results['distances'][0][i]:.3f}")
        print(f"Content: {doc[:200]}...")
