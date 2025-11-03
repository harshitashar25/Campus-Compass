# Campus Compass Architecture

## System Overview

Campus Compass is built on a Retrieval-Augmented Generation (RAG) architecture that combines vector similarity search with large language models to provide accurate, source-cited answers to college-related queries.

## Technical Stack

### Core Technologies
- **Python 3.10+**: Primary language
- **ChromaDB**: Vector database for embeddings storage
- **Sentence Transformers**: Embedding generation (`all-MiniLM-L6-v2`)
- **OpenAI GPT-4**: LLM for answer generation (optional)
- **Streamlit**: Web interface
- **PyPDF, python-docx**: Document parsing

### Data Flow

```
Documents (PDF/DOCX/TXT)
    ↓
Document Processor
  • Parse and extract text
  • Split into chunks (1000 tokens)
  • Generate metadata
    ↓
Vector Store
  • Generate embeddings (384-dim vectors)
  • Store in ChromaDB
  • Index for fast similarity search
    ↓
User Query
    ↓
RAG Pipeline
  • Generate query embedding
  • Search top-k similar chunks
  • Retrieve context
  • Generate answer (LLM or retrieval-only)
    ↓
Response + Sources
```

## Component Details

### 1. Document Processor (`backend/document_processor.py`)

**Purpose**: Parse and prepare documents for vectorization

**Key Methods**:
- `load_document()`: Load PDF, DOCX, or TXT files
- `chunk_text()`: Split text into manageable chunks with overlap
- `process_directory()`: Batch process multiple documents

**Configuration**:
```python
chunk_size: 1000 tokens
chunk_overlap: 200 tokens
encoding: tiktoken cl100k_base
```

**Why Overlapping Chunks**: Ensures context continuity at chunk boundaries

### 2. Vector Store (`backend/vector_store.py`)

**Purpose**: Manage document embeddings and similarity search

**Key Features**:
- **Embedding Model**: `all-MiniLM-L6-v2` (384 dimensions)
- **Database**: ChromaDB with cosine similarity
- **Collection**: Named `campus_documents`
- **Persistence**: Auto-saves to `./vector_db/`

**Methods**:
- `generate_embeddings()`: Convert text to vectors
- `add_documents()`: Index new documents
- `search()`: Retrieve similar chunks
- `rebuild_index()`: Re-index entire corpus

**Search Strategy**:
```python
query_embedding = encode(query)
results = collection.query(
    query_embeddings=[query_embedding],
    n_results=k,
    where=optional_filters
)
```

### 3. RAG Pipeline (`backend/rag_pipeline.py`)

**Purpose**: Orchestrate retrieval and generation

**Workflow**:
1. **Retrieve**: Find top-k relevant chunks
2. **Format**: Create context string with metadata
3. **Generate**: Produce answer using LLM or return top chunk
4. **Cite**: Extract and list source documents

**Modes**:
- **Full RAG**: OpenAI GPT-4 for natural language answers
- **Retrieval-Only**: Return most relevant chunk directly

**Prompt Engineering**:
- System message: Defines bot role and guidelines
- User message: Query + formatted context
- Temperature: 0.1 (deterministic responses)
- Max tokens: 500 per response

**Special Features**:
- `summarize_policy()`: TL;DR mode for concise summaries
- `query()`: Full RAG pipeline
- Source extraction: Regex-based document identification

### 4. Alert System (`backend/alerts.py`)

**Purpose**: Extract and monitor important dates

**Date Detection**:
```python
Patterns:
- "Monday, January 15, 2024"
- "01/15/2024"
- "January 15, 2024"
```

**Event Classification**:
- `registration`: Enrollment periods
- `payment`: Fee deadlines
- `exam`: Test schedules
- `holiday`: Campus closures

**Output**:
- List of upcoming events with dates
- Days remaining calculation
- Contextual descriptions

### 5. Web Interface (`app.py`)

**Purpose**: User-facing Streamlit application

**Layout**:
- **Main**: Chat interface with message history
- **Sidebar**: System info, document management, deadline alerts
- **Sources**: Expandable citations per response

**Session Management**:
- Initialize vector store on first load
- Cache RAG pipeline
- Maintain chat history
- Track system state

## Advanced Features

### Multi-Document Synthesis

**How It Works**:
1. User asks complex question involving multiple topics
2. RAG retrieves chunks from different documents
3. LLM synthesizes information across sources
4. Response cites all relevant documents

**Example**:
```
Query: "What's the last day to drop a course, and what's the financial penalty?"
Sources: [Academic Calendar, Fee Structure]
```

### Smart Chunking

**Strategy**:
- Fixed-size chunks for consistency
- 200-token overlap prevents information loss
- Chunk-level metadata for filtering
- Indexed by document source

**Trade-offs**:
- Smaller chunks: More precise retrieval
- Larger chunks: Better context preservation
- Current: 1000 tokens (balanced)

### Scalability Considerations

**Current Limitations**:
- In-memory ChromaDB (single node)
- Sequential embedding generation
- No document versioning

**Production Improvements**:
- Distributed ChromaDB
- Batch embedding generation
- Document update tracking
- Incremental indexing
- Caching layer (Redis)

## Configuration Files

### `.env`
```bash
OPENAI_API_KEY=sk-...
VECTOR_DB_PATH=./vector_db
CHROMA_COLLECTION_NAME=campus_documents
```

### Model Parameters
```python
# Embeddings
model: "all-MiniLM-L6-v2"
dimension: 384
similarity: cosine

# Chunking
size: 1000 tokens
overlap: 200 tokens

# Retrieval
top_k: 5 chunks
n_results: variable (5-8)

# Generation
temperature: 0.1
max_tokens: 500
```

## Performance Characteristics

### Latency (Typical)
- Embedding generation: ~1s per batch
- Vector search: <10ms
- LLM generation: 2-5s (API dependent)
- Retrieval-only: ~50ms

### Storage
- Embeddings: ~1.5KB per 1000-token chunk
- Metadata: ~200 bytes per chunk
- Example corpus (8 chunks): ~15KB

### Scalability
- Supports: 10,000+ documents
- Query throughput: 100+ QPS (without LLM)
- Memory usage: ~500MB base + model

## Security Considerations

### Current State
- No authentication
- Local data storage
- API key in environment

### Production Checklist
- User authentication/authorization
- API key encryption
- Input sanitization
- Rate limiting
- Audit logging
- Data encryption at rest

## Testing Strategy

### Unit Tests Needed
- Document parser (all formats)
- Chunking algorithm
- Embedding generation
- Search accuracy
- Date extraction
- Source citation

### Integration Tests Needed
- End-to-end query flow
- Multi-document retrieval
- Alert generation
- Web interface interaction

### Test Data
- Sample documents in `documents/`
- Known queries in `setup_demo.py`
- Edge cases (empty files, corrupted PDFs)

## Future Enhancements

### Phase 1: Core Improvements
- [ ] Hybrid search (keyword + semantic)
- [ ] Query reranking
- [ ] Multi-turn conversations
- [ ] Feedback loop (thumbs up/down)

### Phase 2: Advanced Features
- [ ] Question answering over tables
- [ ] Image/document preview
- [ ] Multi-language support
- [ ] Voice interface

### Phase 3: Enterprise
- [ ] SSO integration
- [ ] Admin dashboard
- [ ] Analytics and insights
- [ ] API endpoints
- [ ] Webhook notifications

## Monitoring and Observability

### Metrics to Track
- Query latency (p50, p95, p99)
- Search relevance (retrieval quality)
- Answer accuracy (user feedback)
- API usage costs
- Document freshness

### Logging
```python
Level: INFO
Logs:
- Document processing
- Vector operations
- Query patterns
- Error tracking
```

### Alerting
- High latency queries
- API failures
- Database errors
- Embedding generation failures

## References

- [ChromaDB Documentation](https://docs.trychroma.com/)
- [Sentence Transformers](https://www.sbert.net/)
- [OpenAI API](https://platform.openai.com/docs)
- [Streamlit Docs](https://docs.streamlit.io/)
- [RAG Best Practices](https://www.pinecone.io/learn/retrieval-augmented-generation/)

