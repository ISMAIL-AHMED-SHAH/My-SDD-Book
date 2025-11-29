import os
import re
import logging
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI
from qdrant_client import QdrantClient
from qdrant_client.http import models
from typing import List, Dict
import asyncio
from concurrent.futures import ThreadPoolExecutor
import markdown
from bs4 import BeautifulSoup

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Get environment variables
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")

# Validate environment variables
if not OPENAI_API_KEY:
    raise ValueError("Missing OPENAI_API_KEY environment variable")
if not QDRANT_URL:
    raise ValueError("Missing QDRANT_URL environment variable")
if not QDRANT_API_KEY:
    raise ValueError("Missing QDRANT_API_KEY environment variable")

# Initialize OpenAI client
client = OpenAI(api_key=OPENAI_API_KEY)

# Initialize Qdrant client
qdrant_client = QdrantClient(
    url=QDRANT_URL,
    api_key=QDRANT_API_KEY,
    timeout=30
)

def read_markdown_files(docs_dir: str = "../docs") -> List[Dict[str, str]]:
    """
    Read all markdown files in the specified directory and extract content
    """
    docs_path = Path(docs_dir)
    markdown_files = docs_path.glob("*.md")

    documents = []
    for file_path in markdown_files:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Extract title from the first heading
            title_match = re.search(r'^#\s+(.*)$', content, re.MULTILINE)
            title = title_match.group(1) if title_match else file_path.stem

            documents.append({
                "source": str(file_path),
                "title": title,
                "content": content
            })
            logger.info(f"Read file: {file_path}")
        except Exception as e:
            logger.error(f"Error reading file {file_path}: {e}")
            continue

    logger.info(f"Successfully read {len(documents)} markdown files")
    return documents


def chunk_text(text: str, chunk_size: int = 1000, overlap: int = 100) -> List[str]:
    """
    Split text into overlapping chunks
    """
    # Convert markdown to plain text to accurately count words
    html = markdown.markdown(text)
    plain_text = BeautifulSoup(html, 'html.parser').get_text()

    # Split text into words
    words = plain_text.split()

    chunks = []
    i = 0
    while i < len(words):
        # Get a chunk of the specified size
        chunk_words = words[i:i + chunk_size]
        chunk = " ".join(chunk_words)

        # Add to chunks if it's not empty
        if chunk.strip():
            chunks.append(chunk)

        # Move to the next chunk with overlap
        i += chunk_size - overlap

    logger.info(f"Split content into {len(chunks)} chunks")
    return chunks


def embed_text(text: str) -> List[float]:
    """
    Embed text using OpenAI's embedding API
    """
    try:
        response = client.embeddings.create(
            input=text,
            model="text-embedding-3-small"  # Using the model specified in the spec
        )
        return response.data[0].embedding
    except Exception as e:
        logger.error(f"Error embedding text: {e}")
        raise


def ensure_collection_exists(collection_name: str = "book_content_chunks"):
    """
    Ensure the Qdrant collection exists with the correct configuration
    """
    try:
        collections = qdrant_client.get_collections()
        collection_exists = any(col.name == collection_name for col in collections.collections)

        if not collection_exists:
            # Create the collection with appropriate vector size for OpenAI embeddings
            # OpenAI's text-embedding-3-small returns 1536-dimensional vectors
            qdrant_client.create_collection(
                collection_name=collection_name,
                vectors_config=models.VectorParams(size=1536, distance=models.Distance.COSINE),
            )
            logger.info(f"Created collection: {collection_name}")
        else:
            logger.info(f"Collection {collection_name} already exists")
    except Exception as e:
        logger.error(f"Error checking/creating collection: {e}")
        raise


def upload_chunks_to_qdrant(chunks: List[Dict], collection_name: str = "book_content_chunks"):
    """
    Upload chunks to Qdrant with embeddings
    """
    points = []
    for idx, chunk in enumerate(chunks):
        try:
            # Embed the content
            vector = embed_text(chunk["content"])

            # Create a Qdrant point
            point = models.PointStruct(
                id=idx,
                vector=vector,
                payload={
                    "content": chunk["content"],
                    "source": chunk["source"],
                    "title": chunk.get("title", ""),
                    "page": chunk.get("page", 1),  # Default page number if not specified
                    "chunk_index": idx
                }
            )
            points.append(point)

            if len(points) % 50 == 0:  # Upload in batches of 50
                qdrant_client.upsert(collection_name=collection_name, points=points)
                logger.info(f"Uploaded batch of {len(points)} points to Qdrant")
                points = []  # Reset the batch

        except Exception as e:
            logger.error(f"Error processing chunk {idx}: {e}")
            continue

    # Upload remaining points if any
    if points:
        qdrant_client.upsert(collection_name=collection_name, points=points)
        logger.info(f"Uploaded final batch of {len(points)} points to Qdrant")


def ingest_documents(docs_dir: str = "../docs", collection_name: str = "book_content_chunks"):
    """
    Main ingestion function that reads markdown files, chunks content, embeds, and uploads to Qdrant
    """
    logger.info("Starting document ingestion process")

    # Ensure the collection exists
    ensure_collection_exists(collection_name)

    # Read markdown files
    documents = read_markdown_files(docs_dir)

    if not documents:
        logger.warning("No documents found to ingest")
        return

    # Process each document
    all_chunks = []
    for doc in documents:
        logger.info(f"Processing document: {doc['source']}")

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

    logger.info(f"Total chunks to process: {len(all_chunks)}")

    # Upload all chunks to Qdrant
    upload_chunks_to_qdrant(all_chunks, collection_name)

    logger.info("Document ingestion completed successfully!")


if __name__ == "__main__":
    # Run the ingestion process
    docs_directory = os.getenv("DOCS_DIR", "../docs")  # Changed to correct relative path
    collection_name = os.getenv("QDRANT_COLLECTION", "book_content_chunks")

    logger.info(f"Starting ingestion from directory: {docs_directory}")
    logger.info(f"Target collection: {collection_name}")

    try:
        ingest_documents(docs_directory, collection_name)
    except Exception as e:
        logger.error(f"Ingestion failed: {e}")
        raise