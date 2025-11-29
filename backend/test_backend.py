import pytest
import asyncio
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock
from main import app, embed_query, search_chunks, generate_response_with_context

# Create a test client for the FastAPI app
client = TestClient(app)


def test_root_endpoint():
    """Test the root health check endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "status" in data
    assert data["status"] == "running"


@patch('main.client')  # Mock the OpenAI client
def test_chat_endpoint_basic(mock_openai_client):
    """Test the chat endpoint with a basic query"""
    # Mock the OpenAI embedding response
    mock_embedding_response = MagicMock()
    mock_embedding_response.data = [MagicMock()]
    mock_embedding_response.data[0].embedding = [0.1] * 1536  # 1536 dimensions for text-embedding-3-small
    mock_openai_client.embeddings.create.return_value = mock_embedding_response

    # Mock the OpenAI chat completion response
    mock_chat_response = MagicMock()
    mock_chat_response.choices = [MagicMock()]
    mock_chat_response.choices[0].message.content = "This is a test response from the AI."
    mock_openai_client.chat.completions.create.return_value = mock_chat_response

    # Mock Qdrant client
    with patch('main.qdrant_client') as mock_qdrant:
        mock_search_result = [
            MagicMock(),
            MagicMock(),
            MagicMock()
        ]
        for i, hit in enumerate(mock_search_result):
            hit.payload = {
                "content": f"Test content chunk {i+1}",
                "source": f"test_source_{i+1}.md",
                "page": i + 1
            }
            hit.score = 0.9 - (i * 0.1)  # Decreasing scores
        
        mock_qdrant.search.return_value = mock_search_result

        # Make a request to the chat endpoint
        response = client.post(
            "/api/chat",
            json={"query": "What is SDD?"}
        )

        assert response.status_code == 200
        data = response.json()
        assert "response" in data
        assert "sources" in data
        assert "This is a test response from the AI." in data["response"]


def test_chat_endpoint_empty_query():
    """Test the chat endpoint with an empty query"""
    response = client.post(
        "/api/chat",
        json={"query": ""}
    )

    assert response.status_code == 400
    data = response.json()
    assert "detail" in data


def test_chat_endpoint_missing_query():
    """Test the chat endpoint without a query parameter"""
    response = client.post(
        "/api/chat",
        json={}
    )

    assert response.status_code == 422  # Validation error


@patch('main.client')  # Mock the OpenAI client
def test_chat_endpoint_no_relevant_chunks(mock_openai_client):
    """Test the chat endpoint when no relevant chunks are found"""
    # Mock the OpenAI embedding response
    mock_embedding_response = MagicMock()
    mock_embedding_response.data = [MagicMock()]
    mock_embedding_response.data[0].embedding = [0.1] * 1536
    mock_openai_client.embeddings.create.return_value = mock_embedding_response

    # Mock Qdrant client to return no results
    with patch('main.qdrant_client') as mock_qdrant:
        mock_qdrant.search.return_value = []

        response = client.post(
            "/api/chat",
            json={"query": "What is a non-existent concept?"}
        )

        assert response.status_code == 200
        data = response.json()
        assert "response" in data
        assert "relevant information" in data["response"]


if __name__ == "__main__":
    pytest.main()