import streamlit as st
from rag_system import ToxicologyRAG
import pandas as pd

# Initialize RAG system
@st.cache_resource
def load_rag_system():
    return ToxicologyRAG()

def main():
    st.title("🧬 Toxicology Virtual Control Group RAG System")
    st.markdown("Ask questions about virtual control groups in toxicology research")
    
    # Load RAG system
    rag = load_rag_system()
    
    # Query input
    query = st.text_input("Enter your question:", 
                         placeholder="e.g., What are best practices for virtual control groups?")
    
    # Number of results
    n_results = st.slider("Number of sources to retrieve:", 1, 10, 5)
    
    if st.button("Search") and query:
        with st.spinner("Searching literature..."):
            result = rag.query(query, n_results)
            
            # Display response
            st.subheader("Response")
            st.write(result['response'])
            
            # Display sources
            st.subheader("Sources")
            sources_df = pd.DataFrame(result['sources'])
            st.dataframe(sources_df)
            
            # Display context documents
            with st.expander("View Retrieved Documents"):
                for i, doc in enumerate(result['context_docs']):
                    st.write(f"**Document {i+1} (PMID: {doc['metadata']['pmid']})**")
                    st.write(f"Relevance Score: {doc['relevance_score']:.3f}")
                    st.write(doc['content'][:1000] + "...")
                    st.write("---")

if __name__ == "__main__":
    main()
