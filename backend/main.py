import os
import logging
from typing import Optional, AsyncIterator
from contextlib import asynccontextmanager
from dotenv import load_dotenv
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from openai import OpenAI
from qdrant_client import QdrantClient
from qdrant_client.http import models
import uvicorn

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    """Initialize the application on startup and cleanup on shutdown"""
    logger.info("Starting up RAG Book Agent API")
    ensure_collection_exists()
    yield
    logger.info("Shutting down RAG Book Agent API")

# Initialize FastAPI app with lifespan
app = FastAPI(
    title="RAG Book Agent API",
    description="API for interacting with the AI-powered book assistant using Retrieval-Augmented Generation",
    version="1.0.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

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
    timeout=10
)

# Define data models
class ChatRequest(BaseModel):
    query: str
    context_selection: Optional[str] = None  # Optional parameter for future use


class ChatResponse(BaseModel):
    response: str
    sources: list[str] = []


# Initialize Qdrant collection if needed
def ensure_collection_exists():
    collection_name = "book_content_chunks"

    # Check if the collection exists
    try:
        collections = qdrant_client.get_collections()
        collection_exists = any(col.name == collection_name for col in collections.collections)

        if not collection_exists:
            # Create the collection with appropriate vector size for OpenAI embeddings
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


# Embed the query using OpenAI
def embed_query(query: str) -> list[float]:
    try:
        response = client.embeddings.create(
            input=query,
            model="text-embedding-3-small"
        )
        return response.data[0].embedding
    except Exception as e:
        logger.error(f"Error embedding query: {e}")
        raise


# Search for relevant chunks in Qdrant
def search_chunks(query_embedding: list[float], limit: int = 3) -> list[dict]:
    try:
        collection_name = "book_content_chunks"

        search_result = qdrant_client.search(
            collection_name=collection_name,
            query_vector=query_embedding,
            limit=limit,
            with_payload=True
        )

        chunks = []
        for hit in search_result:
            if hit.payload:
                chunks.append({
                    "content": hit.payload.get("content", ""),
                    "source": hit.payload.get("source", ""),
                    "page": hit.payload.get("page", ""),
                    "score": hit.score
                })

        logger.info(f"Found {len(chunks)} relevant chunks")
        return chunks
    except Exception as e:
        logger.error(f"Error searching chunks: {e}")
        raise


# Generate response using OpenAI with retrieved context
def generate_response_with_context(query: str, chunks: list[dict]) -> str:
    try:
        # Format the context from retrieved chunks
        context = "\n\n".join([f"Source: {chunk['source']}\nContent: {chunk['content']}" for chunk in chunks])

        # Construct the prompt with context
        system_prompt = "You are an AI assistant knowledgeable about Spec-Driven Development (SDD). Answer questions based ONLY on the provided context. If the information is not in the context, say so."
        user_prompt = f"Context: {context}\n\nQuestion: {query}\n\nAnswer: "

        # Generate response using OpenAI
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",  # Using gpt-3.5-turbo for faster responses
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            max_tokens=500,
            temperature=0.7
        )

        return response.choices[0].message.content.strip()
    except Exception as e:
        logger.error(f"Error generating response: {e}")
        raise


# The startup event is handled by the lifespan context manager
# so we don't need the @app.on_event("startup") decorator anymore


@app.get("/")
async def root():
    """Root endpoint for health check"""
    return {"message": "RAG Book Agent API", "status": "running"}


@app.post("/api/chat", response_model=ChatResponse)
async def chat_endpoint(chat_request: ChatRequest):
    """
    Chat endpoint that processes user queries using RAG
    """
    try:
        logger.info(f"Received query: {chat_request.query[:100]}...")

        # Validate query
        if not chat_request.query or len(chat_request.query.strip()) == 0:
            raise HTTPException(status_code=400, detail="Query cannot be empty")

        # Embed the query using OpenAI
        query_embedding = embed_query(chat_request.query)

        # Search Qdrant for top 3 matching chunks
        relevant_chunks = search_chunks(query_embedding, limit=3)

        if not relevant_chunks:
            logger.warning("No relevant chunks found for the query")
            return ChatResponse(
                response="I couldn't find any relevant information in the book to answer your question.",
                sources=[]
            )

        # Generate response using OpenAI with retrieved context
        response_text = generate_response_with_context(chat_request.query, relevant_chunks)

        # Extract sources for response
        sources = list(set([chunk["source"] for chunk in relevant_chunks if chunk["source"]]))

        logger.info("Successfully generated response")
        return ChatResponse(response=response_text, sources=sources)

    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        logger.error(f"Unexpected error in chat endpoint: {e}")
        raise HTTPException(status_code=500, detail=f"An error occurred: {str(e)}")


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)