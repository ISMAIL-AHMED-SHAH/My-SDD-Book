# AI-Generated Book & Intelligent RAG Agent

This project creates a static documentation site hosting a full book, featuring an embedded AI chatbot that answers questions based *only* on the book's content using Retrieval-Augmented Generation (RAG).

## 🚀 Project Overview

- **Frontend**: Docusaurus 3.x documentation site with a "Classic" theme
- **Backend**: FastAPI API with RAG pipeline using OpenAI and Qdrant
- **Chat Interface**: Floating chat widget and dedicated "Chat" page
- **Content**: Minimum 5 chapters with "Key Takeaways" sections

## 📋 Prerequisites

- Python 3.12+
- Node.js 18+ and npm
- OpenAI API key
- Qdrant Vector Database (cloud or local instance)

## 🔧 Setup Instructions

### 1. Clone the repository

```bash
git clone <repository-url>
cd book-generator
```

### 2. Set up the Backend

```bash
cd backend
```

#### Create and activate a virtual environment:

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### Install dependencies:

```bash
pip install -r requirements.txt
```

#### Set up environment variables:

Copy the example environment file and add your API keys:

```bash
cp ../.env.example .env
```

Then edit `.env` and add:

- `OPENAI_API_KEY`: Your OpenAI API key
- `QDRANT_URL`: Your QDRANT URL (e.g., your-cluster-url.gcp.qdrant.tech:6333)
- `QDRANT_API_KEY`: Your Qdrant API key

### 3. Set up the Frontend

```bash
cd frontend
npm install
```

### 4. Set up Book Content

The book content is in the `docs/` directory. You can:

- Edit existing chapter files in `docs/`
- Add new chapter files in the same directory
- Ensure each chapter has a "Key Takeaways" section as required

### 5. Ingest Book Content into Vector Database

First, make sure your Qdrant instance is running and credentials are set in your environment.

```bash
cd backend
python ingest.py
```

This will:
- Read all markdown files from the `docs/` directory
- Chunk the content
- Generate embeddings using OpenAI
- Upload the embedded chunks to Qdrant

### 6. Run the Backend Server

```bash
cd backend
uvicorn main:app --reload
```

The backend API will be available at `http://localhost:8000`.

### 7. Run the Frontend Development Server

In a new terminal:

```bash
cd frontend
npm start
```

The frontend will be available at `http://localhost:3000`.

## 🛠️ API Endpoints

- `POST /api/chat`: Chat endpoint that accepts `{ query: string, context_selection?: string }`
- `GET /`: Health check endpoint

## 📚 Project Structure

```
book-generator/
├── backend/                 # FastAPI backend
│   ├── main.py             # Main API application
│   ├── ingest.py           # Content ingestion script
│   └── requirements.txt    # Python dependencies
├── frontend/               # Docusaurus frontend
│   ├── src/               # Source files
│   │   ├── components/    # React components
│   │   ├── pages/         # Docusaurus pages
│   │   └── services/      # API services
│   ├── docs/              # Book content (markdown)
│   └── docusaurus.config.js # Docusaurus configuration
├── docs/                   # Book source files
├── .env.example           # Environment variables example
└── README.md              # This file
```

## 🧪 Running Tests

### Backend Tests

```bash
cd backend
python -m pytest
```

### Test the ingestion script without connecting to Qdrant

```bash
cd backend
python test_ingest.py
```

## 🔒 Environment Variables

The application requires the following environment variables:

- `OPENAI_API_KEY`: Your OpenAI API key
- `QDRANT_URL`: URL of your Qdrant instance
- `QDRANT_API_KEY`: Your Qdrant API key

## 🚀 Deployment

### Frontend

To build the static site:

```bash
cd frontend
npm run build
```

The built site will be in the `build/` directory and can be deployed to any static hosting service.

### Backend

The backend can be deployed to any service that supports Python applications (like Heroku, AWS, GCP, etc.).

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Add tests if applicable
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.