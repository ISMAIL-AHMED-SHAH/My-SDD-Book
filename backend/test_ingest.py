import os
import sys
from dotenv import load_dotenv
load_dotenv()

print('Environment loaded')

# Import necessary modules
try:
    from ingest import read_markdown_files, chunk_text, ensure_collection_exists, embed_text
    print('Functions imported successfully')
except ImportError as e:
    print(f'Import error: {e}')
    sys.exit(1)

# Test reading markdown files - use the correct path explicitly, ignoring env var
docs_dir = '../docs'  # Explicitly set the correct path
print(f'Reading from docs directory: {docs_dir}')
try:
    documents = read_markdown_files(docs_dir)
    print(f'Successfully read {len(documents)} documents')
except Exception as e:
    print(f'Error reading documents: {e}')

# Test chunking with a sample text
sample_text = 'This is a sample text. ' * 100  # Repeat to have enough text to chunk
try:
    chunks = chunk_text(sample_text)
    print(f'Sample text chunked into {len(chunks)} chunks')
except Exception as e:
    print(f'Error chunking text: {e}')

# Test that other functions can be called (without actually connecting to Qdrant)
try:
    ensure_collection_exists()
    print('Collection check passed')
except Exception as e:
    print(f'Collection check failed (expected if Qdrant is not accessible): {e}')

print('Basic functionality tests completed')