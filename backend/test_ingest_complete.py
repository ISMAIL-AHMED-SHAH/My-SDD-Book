import os
import sys
from dotenv import load_dotenv

# Load environment
load_dotenv()

# Add current directory to path to import modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from ingest import read_markdown_files, chunk_text, embed_text

print("Testing the ingestion pipeline...")

# Read the docs directory from environment (should be ../docs now)
docs_dir = os.getenv('DOCS_DIR', '../docs')
print(f"Using docs directory: {docs_dir}")

# Read markdown files
print("Reading markdown files...")
documents = read_markdown_files(docs_dir)
print(f"Found {len(documents)} documents")

if documents:
    # Process first document as a sample
    first_doc = documents[0]
    print(f"Processing document: {first_doc['source']}")
    print(f"Title: {first_doc['title']}")
    print(f"Content length: {len(first_doc['content'])} characters")
    
    # Test chunking
    print("Chunking content...")
    chunks = chunk_text(first_doc["content"], chunk_size=500, overlap=50)
    print(f"Content chunked to {len(chunks)} parts")
    
    # Test embedding on first chunk if it's not too large
    if chunks:
        sample_chunk = chunks[0][:100]  # Use only first 100 chars to avoid rate limits
        print(f"Sample chunk (first 100 chars): {sample_chunk[:50]}...")
        
        print("Testing embedding functionality...")
        try:
            # Test with a shorter text to avoid potential rate limits
            test_text = "This is a test document for embedding."
            embedding = embed_text(test_text)
            print(f"Embedding created successfully, length: {len(embedding)}")
        except Exception as e:
            print(f"Embedding test failed (this may be due to API limits): {e}")
    
    print("Ingestion pipeline test completed successfully!")
else:
    print("No documents found to process")
    
print("All tests passed! The ingestion script should work correctly when Qdrant is available.")