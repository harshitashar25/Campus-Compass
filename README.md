# Campus Compass - The AI Oracle for Your College

## Overview
Campus Compass is an AI-powered chatbot that serves as the single source of truth for all college-related queries. Using Retrieval-Augmented Generation (RAG), it provides accurate answers from official college documents.

## Features
- **Document Processing**: Ingest PDFs, DOCX, and TXT files
- **Vector Search**: Lightning-fast semantic search using embeddings
- **Source Citation**: Every answer includes references to official documents
- **Multi-Document Synthesis**: Answers complex questions across multiple sources
- **TL;DR Summarizer**: Concise policy summaries
- **Personalized Alerts**: Academic calendar reminders

## Installation

1. Install core dependencies:
```bash
pip install chromadb sentence-transformers pypdf python-docx python-dotenv streamlit tiktoken google-generativeai
```

2. (Optional) For full Gemini integration, set up environment variables:
```bash
export GEMINI_API_KEY="your_gemini_api_key_here"
```
Or create a `.env` file with:
```
GEMINI_API_KEY=your_gemini_api_key_here
```

3. Set up the system with demo documents:
```bash
python setup_demo.py
```

4. Run the application:
```bash
streamlit run app.py
```

## Documentation

- **[README.md](README.md)** - This file - quick overview
- **[GETTING_STARTED.md](GETTING_STARTED.md)** - Detailed setup guide
- **[ARCHITECTURE.md](ARCHITECTURE.md)** - Technical deep-dive
- **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Complete status and features
- **[SYSTEM_DIAGRAM.md](SYSTEM_DIAGRAM.md)** - Visual system diagrams
- **[FILE_STRUCTURE.md](FILE_STRUCTURE.md)** - File organization guide

## Project Structure
```
.
├── app.py                      # Streamlit web interface
├── setup_demo.py              # Setup and demo script
├── backend/
│   ├── __init__.py
│   ├── document_processor.py  # Document ingestion and processing
│   ├── vector_store.py        # Vector database management
│   ├── rag_pipeline.py        # RAG core logic
│   └── alerts.py              # Alert system
├── documents/                  # Place your college documents here
│   ├── student_handbook.txt
│   ├── academic_calendar_detailed.txt
│   └── library_regulations.txt
├── vector_db/                  # Vector database storage (auto-generated)
├── requirements.txt            # Python dependencies
└── *.md                        # Documentation files
```

## Quick Start

### Option 1: Using Demo Documents (Already Set Up)
1. Just run: `streamlit run app.py`
2. The system is pre-loaded with 3 example documents

### Option 2: Using Your Own Documents
1. Add your college documents (PDF, DOCX, TXT) to the `documents/` folder
2. Rebuild the vector index:
```bash
python setup_demo.py
```
Or manually:
```bash
python -c "from backend.vector_store import VectorStore; vs = VectorStore(); vs.rebuild_index('documents/')"
```
3. Start the web app: `streamlit run app.py`

## Usage
- Ask questions in the chat interface
- Click "📅 Check Deadlines" in the sidebar for upcoming events
- Use "summarize" or "tldr" in your query for concise summaries

## Example Queries
- "What's the fine for a late library book?"
- "When is the last day to drop a course?"
- "Summarize the plagiarism policy"
- "What's the registration deadline for fall semester?"

## License
MIT License

