# 🤖 Agentic RAG Chatbot

An intelligent document Q&A system built on a multi-agent architecture. Upload documents in multiple formats, ask questions in natural language, and get accurate answers powered by Google Gemini 2.0 Flash — with full source attribution and semantic retrieval via FAISS.

---

## 🏗️ Architecture Overview

The system is built around four specialized agents that communicate through a custom **Model Context Protocol (MCP)**:

| Agent | Responsibility |
|---|---|
| `IngestionAgent` | Parses documents and splits them into text chunks |
| `RetrievalAgent` | Builds the FAISS vector index and performs semantic search |
| `LLMResponseAgent` | Generates answers using Google Gemini 2.0 Flash |
| `CoordinatorAgent` | Orchestrates the full pipeline and manages agent interactions |

### MCP Message Structure

All agents communicate through structured MCP messages with unique trace IDs for full observability:

```json
{
  "sender": "RetrievalAgent",
  "receiver": "LLMResponseAgent",
  "type": "CONTEXT_RESPONSE",
  "trace_id": "abc-123",
  "timestamp": "2024-01-01T12:00:00",
  "payload": {
    "retrieved_context": ["...", "..."],
    "query": "What are the key findings?"
  }
}
```

### MCP Message Flow

```
User Query → CoordinatorAgent → RetrievalAgent → LLMResponseAgent → Response
                  ↓                   ↓                  ↓
             RETRIEVAL_REQ      CONTEXT_RESP      RESPONSE_COMPLETE
```

---

## 📁 Project Structure

```
agentic-rag-chatbot/
├── agents/
│   ├── __init__.py
│   ├── ingestion_agent.py      # Document parsing and chunking
│   ├── retrieval_agent.py      # FAISS vector store and semantic search
│   └── llm_response_agent.py   # Gemini 2.0 Flash response generation
├── core/
│   ├── __init__.py
│   ├── mcp_protocol.py         # In-memory MCP message passing system
│   ├── document_parser.py      # Multi-format document parsers
│   └── vector_store.py         # FAISS vector store with SentenceTransformers
├── ui/
│   ├── __init__.py
│   └── streamlit_app.py        # Streamlit web interface
├── uploads/                    # Uploaded documents (auto-created)
├── outputs/                    # Screenshots
│   ├── homepage.jpg
│   ├── upload_docs.jpg
│   └── chat_response.jpg
├── main.py                     # CoordinatorAgent and app entry point
├── requirements.txt            # Python dependencies
├── .env                        # API key configuration (create this)
└── README.md
```

---

## ✨ Features

### 📄 Multi-Format Document Support
| Format | What is parsed |
|---|---|
| PDF | All pages via PyPDF2 |
| PPTX | Slide text via python-pptx |
| DOCX | Paragraphs via python-docx |
| CSV | Tabular rows via pandas |
| TXT / MD | Raw plain text |

### 🤖 Agentic Pipeline
- Independent agents with single responsibilities
- Structured MCP message passing with trace ID tracking
- In-memory message queue with full history for debugging
- Robust error handling at every stage

### 🔍 Semantic Retrieval
- Embeddings via `SentenceTransformers` (`all-MiniLM-L6-v2`, 384-dim)
- FAISS `IndexFlatIP` with cosine similarity (normalized vectors)
- Configurable `top_k` retrieval and chunk size with overlap
- Relevance scores returned with every result

### 💬 Chat Interface
- Multi-turn conversation with persistent chat history
- Source attribution showing filename and relevance score per answer
- Live status updates during document processing
- One-click system clear and reset

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8+
- Google Gemini API key — get one free at [Google AI Studio](https://aistudio.google.com/app/apikey)

### 1. Clone the Repository
```bash
git clone https://github.com/chakrikaguttameedi/agentic-rag-chatbot
cd agentic-rag-chatbot
```

### 2. Create a Virtual Environment (recommended)
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment
Create a `.env` file in the project root:
```env
GEMINI_API_KEY=your_gemini_api_key_here
```

### 5. Run the Application
```bash
streamlit run ui/streamlit_app.py
```

Open `http://localhost:8501` in your browser.

---

## 📋 Dependencies

```
streamlit==1.28.1
google-genai==0.3.0
faiss-cpu==1.7.4
sentence-transformers==2.2.2
PyPDF2==3.0.1
python-pptx==0.6.21
python-docx==0.8.11
pandas==2.0.3
openpyxl==3.1.2
pydantic==2.4.2
typing-extensions==4.8.0
python-dotenv==1.0.0
```

---

## 🔄 System Workflow

1. **Upload** — User uploads one or more documents via the Streamlit interface
2. **Ingestion** — `IngestionAgent` parses each file and splits content into overlapping text chunks
3. **Indexing** — `RetrievalAgent` receives an `INGESTION_COMPLETE` MCP message and builds the FAISS index with normalized embeddings
4. **Query** — User types a question in the chat interface
5. **Retrieval** — `RetrievalAgent` encodes the query and searches the FAISS index for the top-5 most relevant chunks
6. **Generation** — `LLMResponseAgent` receives a `CONTEXT_RESPONSE` MCP message and calls Gemini 2.0 Flash with the retrieved context
7. **Display** — The answer is shown with source filenames and relevance scores

---

## 🔧 Configuration

### Change the Embedding Model
Edit `core/vector_store.py`:
```python
# Default is all-MiniLM-L6-v2 (384 dimensions)
self.model = SentenceTransformer("your-preferred-model")
self.dimension = <model_output_dimension>
```

### Change Chunk Size / Overlap
Edit `core/document_parser.py`:
```python
chunks = self._create_chunks(content, chunk_size=500, overlap=50)
```

### Change Number of Retrieved Chunks
Edit `main.py`:
```python
self.retrieval_agent.search_documents(query, top_k=5, trace_id=trace_id)
```

---

## 🧪 Testing

### Test LLM Connection
```bash
python main.py
```

### Test Individual Agents
```python
from agents.ingestion_agent import IngestionAgent

agent = IngestionAgent()
docs = agent.process_documents(["path/to/file.pdf"], trace_id="test-001")
print(agent.get_processing_stats())
```

---

## 📊 Outputs

### Homepage
![Homepage](outputs/homepage.jpg)

### Document Upload
![Upload Documents](outputs/upload_docs.jpg)

### Chat Response with Sources
![Chat Response](outputs/chat_response.jpg)

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| LLM | Google Gemini 2.0 Flash (`google-genai`) |
| Vector Store | FAISS (`faiss-cpu`) |
| Embeddings | SentenceTransformers `all-MiniLM-L6-v2` |
| Agent Communication | Custom MCP (`pydantic` models + in-memory queue) |
| Document Parsing | PyPDF2, python-pptx, python-docx, pandas |
| Frontend | Streamlit |
| Config | python-dotenv |

---

## 🔮 Future Improvements

- Persistent vector store (save/load FAISS index to disk)
- Semantic chunking instead of fixed-size chunking
- Chat history persistence across sessions
- Multi-language document support
- User authentication and document-level access control
- Distributed agent architecture for high-volume workloads

---

## 📄 License

This project is licensed under the MIT License.
