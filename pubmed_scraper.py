from Bio import Entrez
import pandas as pd
import time
import json
from tqdm import tqdm

class PubMedScraper:
    def __init__(self, email):
        Entrez.email = email  # Required by NCBI
        
    def search_pubmed(self, query, max_results=10000):
        """Search PubMed and return PMIDs"""
        handle = Entrez.esearch(
            db="pubmed",
            term=query,
            retmax=max_results,
            sort="relevance"
        )
        results = Entrez.read(handle)
        handle.close()
        return results["IdList"]
    
    def fetch_abstracts(self, pmids, batch_size=100):
        """Fetch abstracts for given PMIDs"""
        abstracts = []
        
        for i in tqdm(range(0, len(pmids), batch_size)):
            batch = pmids[i:i+batch_size]
            
            handle = Entrez.efetch(
                db="pubmed",
                id=batch,
                rettype="abstract",
                retmode="xml"
            )
            
            records = Entrez.read(handle)
            handle.close()
            
            for record in records['PubmedArticle']:
                try:
                    article = record['MedlineCitation']['Article']
                    
                    # Extract abstract
                    abstract_text = ""
                    if 'Abstract' in article:
                        abstract_parts = article['Abstract']['AbstractText']
                        if isinstance(abstract_parts, list):
                            abstract_text = " ".join([str(part) for part in abstract_parts])
                        else:
                            abstract_text = str(abstract_parts)
                    
                    # Extract metadata
                    pmid = record['MedlineCitation']['PMID']
                    title = article.get('ArticleTitle', '')
                    
                    # Publication date
                    pub_date = ""
                    if 'Journal' in article and 'JournalIssue' in article['Journal']:
                        if 'PubDate' in article['Journal']['JournalIssue']:
                            date_info = article['Journal']['JournalIssue']['PubDate']
                            year = date_info.get('Year', '')
                            month = date_info.get('Month', '')
                            pub_date = f"{year}-{month}" if month else year
                    
                    abstracts.append({
                        'pmid': str(pmid),
                        'title': title,
                        'abstract': abstract_text,
                        'publication_date': pub_date,
                        'journal': article.get('Journal', {}).get('Title', '')
                    })
                    
                except Exception as e:
                    print(f"Error processing record: {e}")
                    continue
            
            time.sleep(0.5)  # Rate limiting
        
        return abstracts

# Usage example
if __name__ == "__main__":
    scraper = PubMedScraper("your_email@example.com")  # Replace with your email
    
    # Define search queries
    queries = [
        '("virtual control group" OR "historical control" OR "external control") AND toxicology',
        '"virtual control" AND "non-clinical" AND toxicology',
        '"historical control data" AND toxicology AND safety'
    ]
    
    all_abstracts = []
    for query in queries:
        print(f"Searching for: {query}")
        pmids = scraper.search_pubmed(query, max_results=5000)
        print(f"Found {len(pmids)} articles")
        
        abstracts = scraper.fetch_abstracts(pmids)
        all_abstracts.extend(abstracts)
    
    # Remove duplicates
    df = pd.DataFrame(all_abstracts)
    df = df.drop_duplicates(subset=['pmid'])
    
    # Save to CSV
    df.to_csv('toxicology_abstracts.csv', index=False)
    print(f"Saved {len(df)} unique abstracts")
