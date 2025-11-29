import os
import sys
sys.path.append('.')
from dotenv import load_dotenv
load_dotenv()

print('Step 1: Environment loaded')

# Test just the imports and basic setup
from openai import OpenAI
from qdrant_client import QdrantClient

print('Step 2: All imports successful')

# Initialize clients
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
qdrant_client = QdrantClient(
    url=os.getenv('QDRANT_URL'),
    api_key=os.getenv('QDRANT_API_KEY'),
    timeout=10
)

print('Step 3: Clients initialized successfully')

# Test the functions from the ingest file without running it completely
from ingest import read_markdown_files

docs_dir = os.getenv('DOCS_DIR', '../docs')
documents = read_markdown_files(docs_dir)
print(f'Step 4: Successfully read {len(documents)} documents')

print('Success: Basic functionality test passed!')