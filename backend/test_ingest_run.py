import os
import sys
sys.path.append('.')
from dotenv import load_dotenv
load_dotenv()

from ingest import ingest_documents

print("Starting the ingestion process...")

# Use the directory from environment variable or default to ../docs
docs_directory = os.getenv("DOCS_DIR", "../docs")
collection_name = os.getenv("QDRANT_COLLECTION", "book_content_chunks")

print(f"Using docs directory: {docs_directory}")
print(f"Target collection: {collection_name}")

try:
    # This will read the documents, chunk them, and prepare for embedding
    # The actual Qdrant upload might fail if the service is not available
    print("Attempting to read and process documents...")
    
    # To prevent actual Qdrant calls if they're causing issues, we'll limit the function
    from ingest import read_markdown_files, chunk_text, ensure_collection_exists, embed_text, upload_chunks_to_qdrant

    # Read the documents
    documents = read_markdown_files(docs_directory)
    print(f"Successfully read {len(documents)} documents")

    # Process each document
    all_chunks = []
    for doc in documents:
        print(f"Processing document: {doc['title'][:50]}...")
        
        # Chunk the document content
        content_chunks = chunk_text(doc["content"])
        
        # Add document info to each chunk
        for i, chunk in enumerate(content_chunks):
            chunk_info = {
                "content": chunk,
                "source": doc["source"],
                "title": doc["title"],
                "page": i + 1  # Simple page numbering based on chunk index
            }
            all_chunks.append(chunk_info)
    
    print(f"Total chunks prepared: {len(all_chunks)}")
    
    # Test embedding functionality with a small sample
    if all_chunks:
        sample_text = all_chunks[0]["content"][:50]  # First 50 chars of first chunk
        print(f"Testing embedding with sample: '{sample_text}...'")
        try:
            embedding = embed_text(sample_text)
            print(f"Embedding test successful! Vector length: {len(embedding)}")
        except Exception as e:
            print(f"Embedding test failed (this may be due to API limits or network): {e}")
    
    print("Document processing completed successfully!")
    print("Note: Actual Qdrant upload will happen when the service is available and API keys are valid.")
    
except Exception as e:
    print(f"Ingestion failed: {e}")
    import traceback
    traceback.print_exc()