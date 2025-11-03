# Getting Started with Campus Compass

Welcome to Campus Compass! This guide will help you get up and running quickly.

## Prerequisites

- Python 3.10 or higher
- pip (Python package installer)

## Step-by-Step Setup

### 1. Install Dependencies

Install all required packages:

```bash
pip install chromadb sentence-transformers pypdf python-docx python-dotenv streamlit tiktoken google-generativeai
```

**Note**: If you encounter any dependency conflicts, install core packages first:
```bash
pip install chromadb sentence-transformers pypdf python-docx streamlit tiktoken
```

### 2. (Optional) Set Up Gemini Integration

For full LLM-powered responses, add your Gemini API key:

**Option A: Environment Variable (Terminal)**
```bash
export GEMINI_API_KEY="your_api_key_here"
```

**Option B: .env File**
```bash
echo "GEMINI_API_KEY=your_api_key_here" > .env
```

**Note**: The system works without an API key in "retrieval-only" mode, providing relevant document excerpts.

### 3. Initialize with Demo Documents

Run the setup script to build the vector database:

```bash
python setup_demo.py
```

This will:
- Process 3 example documents (Student Handbook, Academic Calendar, Library Regulations)
- Create embeddings
- Build the vector index
- Run demonstration queries

You should see output like:
```
✅ Vector index built successfully!
   Total chunks indexed: 8
```

### 4. Launch the Web Interface

Start the Streamlit app:

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## Using Campus Compass

### Basic Queries

Ask questions in natural language:
- "What's the fine for a late library book?"
- "When is the last day to drop a course?"
- "What are the registration deadlines?"

### Summarization

Request concise summaries:
- "Summarize the plagiarism policy"
- "TL;DR the library rules"
- "Give me a summary of academic policies"

### Deadline Alerts

Click "📅 Check Deadlines" in the sidebar to see upcoming:
- Registration periods
- Payment due dates
- Exam schedules
- Campus holidays

### Viewing Sources

Every answer includes a "Sources" expander showing the documents referenced.

## Adding Your Own Documents

### Supported Formats
- `.pdf` - PDF documents
- `.docx` - Microsoft Word documents
- `.txt` - Plain text files

### Steps

1. Place documents in the `documents/` folder
2. Rebuild the index:
   ```bash
   python setup_demo.py
   ```
3. Refresh the web app or click "🔄 Initialize System"

### Document Tips

- Use clear, descriptive filenames (e.g., `academic_calendar_2024.pdf`)
- Ensure documents are readable (not scanned images without OCR)
- Organize by topic for better retrieval

## Understanding the Architecture

### Core Components

1. **Document Processor** (`backend/document_processor.py`)
   - Loads and parses documents
   - Splits into chunks with overlap
   - Extracts metadata

2. **Vector Store** (`backend/vector_store.py`)
   - Generates embeddings using sentence transformers
   - Stores in ChromaDB for fast similarity search
   - Handles retrieval operations

3. **RAG Pipeline** (`backend/rag_pipeline.py`)
   - Retrieves relevant context
   - Generates answers with LLM (if configured)
   - Formats and cites sources

4. **Alerts System** (`backend/alerts.py`)
   - Extracts dates from documents
   - Tracks upcoming deadlines
   - Generates reminders

### How It Works

```
User Query
    ↓
Convert to Embedding
    ↓
Search Vector Database
    ↓
Retrieve Top Context Chunks
    ↓
Generate Answer (Optional LLM)
    ↓
Return Response + Sources
```

## Troubleshooting

### "No documents found in vector database"
**Solution**: Run `python setup_demo.py` to build the index

### "OpenAI API key not found"
**Solution**: Set your API key (see Step 2) or use retrieval-only mode

### "Module not found" errors
**Solution**: Reinstall dependencies: `pip install chromadb sentence-transformers pypdf python-docx streamlit tiktoken`

### App doesn't launch
**Solution**: Check if port 8501 is available: `lsof -i :8501`

### Slow responses
**Cause**: First run downloads embedding model (~100MB)
**Solution**: Wait for model download, subsequent runs are faster

## Advanced Usage

### Command-Line Interface

Query from terminal:
```bash
python backend/rag_pipeline.py
```

Rebuild index manually:
```bash
python backend/vector_store.py rebuild documents/
```

Check vector database info:
```bash
python backend/vector_store.py info
```

### Customization

**Change Embedding Model**: Edit `backend/vector_store.py`:
```python
self.embedding_model = SentenceTransformer("your-model-name")
```

**Adjust Chunk Size**: Edit `backend/document_processor.py`:
```python
self.chunk_size = 1500  # Larger chunks
```

**Modify RAG Prompt**: Edit `backend/rag_pipeline.py` in `generate_answer()`

## Next Steps

- Add more college documents
- Customize the LLM prompts
- Integrate with your college's existing systems
- Add user authentication
- Deploy to cloud hosting

## Support

For issues or questions:
1. Check the README.md
2. Review example documents in `documents/`
3. Examine the demo queries in `setup_demo.py`

Happy navigating your college! 🗺️

