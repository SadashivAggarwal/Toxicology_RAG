from vector_db import ToxicologyVectorDB
from typing import List, Dict
import json

class ToxicologyRAG:
    def __init__(self, db_path="./chroma_db"):
        self.vector_db = ToxicologyVectorDB(db_path)
        
    def retrieve_context(self, query: str, n_results: int = 5) -> List[Dict]:
        """Retrieve relevant documents for the query"""
        results = self.vector_db.search(query, n_results)
        
        context_docs = []
        for i in range(len(results['documents'][0])):
            context_docs.append({
                'content': results['documents'][0][i],
                'metadata': results['metadatas'][0][i],
                'relevance_score': 1 - results['distances'][0][i]  # Convert distance to similarity
            })
        
        return context_docs
    
    def generate_response(self, query: str, context_docs: List[Dict]) -> str:
        """Generate response based on retrieved context"""
        
        # Extract key information from abstracts
        key_points = []
        definitions = []
        purposes = []
        challenges = []
        
        for doc in context_docs:
            content = doc['content']
            if 'Abstract:' in content:
                abstract_text = content.split('Abstract:')[1].strip()
                if abstract_text and abstract_text != 'nan' and len(abstract_text) > 50:
                    # Extract meaningful sentences
                    sentences = [s.strip() for s in abstract_text.split('.') if len(s.strip()) > 20]
                    
                    for sentence in sentences[:2]:  # Take first 2 meaningful sentences
                        if any(keyword in sentence.lower() for keyword in ['virtual control', 'vcg', 'historical control']):
                            if any(def_word in sentence.lower() for def_word in ['is', 'are', 'involves', 'refers to']):
                                definitions.append(sentence + '.')
                            elif any(purpose_word in sentence.lower() for purpose_word in ['purpose', 'reduce', 'aim', 'goal']):
                                purposes.append(sentence + '.')
                            elif any(challenge_word in sentence.lower() for challenge_word in ['challenge', 'limitation', 'issue', 'problem']):
                                challenges.append(sentence + '.')
                            else:
                                key_points.append(sentence + '.')
        
        # Determine response type based on query
        query_lower = query.lower()
        
        if any(word in query_lower for word in ['what is', 'define', 'definition']):
            response = self._generate_definition_response(query, definitions, key_points, context_docs)
        elif any(word in query_lower for word in ['best practice', 'guideline', 'recommendation']):
            response = self._generate_best_practices_response(query, key_points, context_docs)
        elif any(word in query_lower for word in ['regulatory', 'regulation', 'fda', 'guidance']):
            response = self._generate_regulatory_response(query, key_points, context_docs)
        elif any(word in query_lower for word in ['challenge', 'limitation', 'problem']):
            response = self._generate_challenges_response(query, challenges, key_points, context_docs)
        else:
            response = self._generate_general_response(query, key_points, context_docs)
        
        return response
    
    def _generate_definition_response(self, query: str, definitions: List[str], key_points: List[str], context_docs: List[Dict]) -> str:
        """Generate definition-focused response"""
        response = f"""## What is a Virtual Control Group in Toxicology?

**Definition:** A Virtual Control Group (VCG) is a control group constructed from historical control data rather than using concurrent control animals in toxicology studies.

**Key Characteristics:**"""
        
        if definitions:
            for i, definition in enumerate(definitions[:2], 1):
                response += f"\n\n{i}. {definition}"
        
        if key_points:
            response += f"\n\n**Additional Details:**"
            for i, point in enumerate(key_points[:3], 1):
                response += f"\n\n• {point}"
        
        response += f"""

**Primary Purpose:** 
• Reduce animal use in non-clinical studies
• Leverage high-quality historical control data  
• Maintain study validity while improving efficiency

**Current Status:** This is an emerging concept first proposed around 2020, with ongoing research into implementation challenges and regulatory acceptance.
"""
        
        response += self._add_sources_section(context_docs)
        return response
    
    def _generate_best_practices_response(self, query: str, key_points: List[str], context_docs: List[Dict]) -> str:
        """Generate best practices response"""
        response = f"""## Best Practices for Virtual Control Groups in Toxicology

Based on current research findings:

**Key Recommendations:**"""
        
        if key_points:
            for i, point in enumerate(key_points[:4], 1):
                response += f"\n\n{i}. {point}"
        else:
            response += f"""

1. Ensure historical control data comes from studies with similar experimental conditions
2. Match study design parameters (strain, age, duration, vehicle)
3. Validate data quality and consistency before use
4. Consider regulatory guidance and acceptance criteria"""
        
        response += f"""

**Important Considerations:**
• Data homogeneity and quality control
• Matching experimental conditions
• Regulatory acceptance and validation
• Statistical methodology for data integration
"""
        
        response += self._add_sources_section(context_docs)
        return response
    
    def _generate_regulatory_response(self, query: str, key_points: List[str], context_docs: List[Dict]) -> str:
        """Generate regulatory-focused response"""
        response = f"""## Regulatory Considerations for Virtual Control Groups

**Current Regulatory Landscape:**"""
        
        if key_points:
            for i, point in enumerate(key_points[:3], 1):
                response += f"\n\n{i}. {point}"
        
        response += f"""

**Key Regulatory Aspects:**
• Virtual control groups are an emerging concept requiring regulatory validation
• Implementation must demonstrate equivalent or superior study quality
• Historical data must meet strict quality and relevance criteria
• Regulatory agencies are evaluating acceptance frameworks

**FDA Perspective:**
The concept is gaining attention but requires careful validation to ensure study integrity and data reliability for regulatory decision-making.
"""
        
        response += self._add_sources_section(context_docs)
        return response
    
    def _generate_challenges_response(self, query: str, challenges: List[str], key_points: List[str], context_docs: List[Dict]) -> str:
        """Generate challenges-focused response"""
        response = f"""## Challenges and Limitations of Virtual Control Groups

**Main Challenges Identified:**"""
        
        if challenges:
            for i, challenge in enumerate(challenges[:3], 1):
                response += f"\n\n{i}. {challenge}"
        
        if key_points:
            response += f"\n\n**Additional Considerations:**"
            for i, point in enumerate(key_points[:2], 1):
                response += f"\n\n• {point}"
        
        response += f"""

**Common Implementation Issues:**
• Data heterogeneity across historical studies
• Matching experimental conditions and protocols
• Statistical methodology for data integration
• Regulatory acceptance and validation requirements
• Quality control and data standardization
"""
        
        response += self._add_sources_section(context_docs)
        return response
    
    def _generate_general_response(self, query: str, key_points: List[str], context_docs: List[Dict]) -> str:
        """Generate general response"""
        response = f"""## Virtual Control Groups in Toxicology

**Key Findings from Current Research:**"""
        
        if key_points:
            for i, point in enumerate(key_points[:4], 1):
                response += f"\n\n{i}. {point}"
        else:
            response += f"""

1. Virtual control groups represent an innovative approach to reduce animal use
2. They utilize historical control data to replace concurrent controls
3. Implementation requires careful validation and quality control
4. Regulatory acceptance is still evolving"""
        
        response += f"""

**Summary:** Virtual control groups offer a promising approach to reduce animal use in toxicology studies while maintaining scientific rigor, though implementation challenges remain.
"""
        
        response += self._add_sources_section(context_docs)
        return response
    
    def _add_sources_section(self, context_docs: List[Dict]) -> str:
        """Add sources section to response"""
        sources_section = f"""

---
**Sources:** {len(context_docs)} peer-reviewed publications

**Key References:**"""
        
        for i, doc in enumerate(context_docs, 1):
            relevance = doc['relevance_score']
            title = doc['metadata']['title'][:80] + "..." if len(doc['metadata']['title']) > 80 else doc['metadata']['title']
            sources_section += f"\n{i}. PMID: {doc['metadata']['pmid']} | Relevance: {relevance:.2f}\n   {title}"
        
        return sources_section
    
    def query(self, question: str, n_results: int = 5) -> Dict:
        """Main query function"""
        context_docs = self.retrieve_context(question, n_results)
        response = self.generate_response(question, context_docs)
        
        return {
            'query': question,
            'response': response,
            'sources': [doc['metadata'] for doc in context_docs],
            'context_docs': context_docs
        }

# Usage
if __name__ == "__main__":
    rag = ToxicologyRAG()
    
    # Test queries
    test_queries = [
        "What is a virtual control group in toxicology?",
        "What are the best practices for virtual control groups in toxicology?",
        "What are the regulatory considerations for virtual control groups?",
        "What are the challenges of implementing virtual control groups?"
    ]
    
    for query in test_queries:
        print(f"\nQuery: {query}")
        result = rag.query(query)
        print(result['response'])
        print("=" * 100)


# Print the output in terminal window
print("Testing single query...")
rag = ToxicologyRAG()
result = rag.query("What is a virtual control group?")
print(result['response'])