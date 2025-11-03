# Campus Compass - Documentation Index

Welcome to Campus Compass! This index helps you navigate all the documentation.

## 🚀 Quick Links

### For First-Time Users
1. **[README.md](README.md)** - Start here for overview and quick setup
2. **[GETTING_STARTED.md](GETTING_STARTED.md)** - Step-by-step installation guide
3. Run `streamlit run app.py` to launch the application

### For Developers
1. **[ARCHITECTURE.md](ARCHITECTURE.md)** - Technical architecture and design decisions
2. **[SYSTEM_DIAGRAM.md](SYSTEM_DIAGRAM.md)** - Visual system diagrams
3. **[FILE_STRUCTURE.md](FILE_STRUCTURE.md)** - Code organization and module structure

### For Judges/Evaluators
1. **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Complete project status and features
2. **[SYSTEM_DIAGRAM.md](SYSTEM_DIAGRAM.md)** - System architecture overview
3. **Demo**: Run `python setup_demo.py` to see the system in action

## 📚 Documentation Files

| Document | Size | Purpose | Audience |
|----------|------|---------|----------|
| [README.md](README.md) | 3.3KB | Quick overview, features, installation | Everyone |
| [GETTING_STARTED.md](GETTING_STARTED.md) | 5.0KB | Detailed setup and usage guide | End users |
| [ARCHITECTURE.md](ARCHITECTURE.md) | 7.6KB | Technical deep-dive, design decisions | Developers |
| [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) | 7.7KB | Complete project status and deliverables | Judges/Evaluators |
| [SYSTEM_DIAGRAM.md](SYSTEM_DIAGRAM.md) | 36KB | Visual diagrams and workflows | All |
| [FILE_STRUCTURE.md](FILE_STRUCTURE.md) | 7.0KB | Code organization guide | Developers |

## 🎯 Documentation by Topic

### Understanding the System
- **What is Campus Compass?** → [README.md](README.md#overview)
- **How does it work?** → [ARCHITECTURE.md](ARCHITECTURE.md#system-overview)
- **What are the components?** → [SYSTEM_DIAGRAM.md](SYSTEM_DIAGRAM.md)

### Getting Started
- **Installation** → [GETTING_STARTED.md](GETTING_STARTED.md#step-by-step-setup)
- **First run** → [GETTING_STARTED.md](GETTING_STARTED.md#using-campus-compass)
- **Adding documents** → [GETTING_STARTED.md](GETTING_STARTED.md#adding-your-own-documents)

### Technical Details
- **RAG Architecture** → [ARCHITECTURE.md](ARCHITECTURE.md#data-flow)
- **Vector Database** → [ARCHITECTURE.md](ARCHITECTURE.md#component-details)
- **LLM Integration** → [ARCHITECTURE.md](ARCHITECTURE.md#3-rag-pipeline-backendrag_pipelinepy)
- **Code Structure** → [FILE_STRUCTURE.md](FILE_STRUCTURE.md)

### Features & Capabilities
- **Core Features** → [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md#core-features-implemented)
- **Bonus Features** → [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md#bonus-features-completed)
- **Advanced Usage** → [ARCHITECTURE.md](ARCHITECTURE.md#advanced-features)

### Project Status
- **Implementation Status** → [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md#implementation-status)
- **Test Results** → [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md#demo-results)
- **Competition Readiness** → [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md#competition-readiness)

## 🔍 Finding Information

### By Role

#### You are a **Student** (User)
- Start with: [README.md](README.md)
- Then read: [GETTING_STARTED.md](GETTING_STARTED.md)
- View diagrams: [SYSTEM_DIAGRAM.md](SYSTEM_DIAGRAM.md#high-level-architecture)

#### You are a **Developer**
- Start with: [ARCHITECTURE.md](ARCHITECTURE.md)
- Code structure: [FILE_STRUCTURE.md](FILE_STRUCTURE.md)
- Diagrams: [SYSTEM_DIAGRAM.md](SYSTEM_DIAGRAM.md)

#### You are a **Judge/Evaluator**
- Start with: [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)
- Architecture: [SYSTEM_DIAGRAM.md](SYSTEM_DIAGRAM.md)
- Demo: Run `python setup_demo.py`

### By Task

#### I want to **install and run** Campus Compass
1. [README.md](README.md#installation) - Quick overview
2. [GETTING_STARTED.md](GETTING_STARTED.md#step-by-step-setup) - Detailed steps
3. Run: `streamlit run app.py`

#### I want to **understand how it works**
1. [ARCHITECTURE.md](ARCHITECTURE.md#technical-stack) - Technical stack
2. [SYSTEM_DIAGRAM.md](SYSTEM_DIAGRAM.md#data-flow-diagram) - Data flow
3. [ARCHITECTURE.md](ARCHITECTURE.md#component-details) - Components

#### I want to **customize or extend** the system
1. [FILE_STRUCTURE.md](FILE_STRUCTURE.md#module-dependencies) - Module structure
2. [ARCHITECTURE.md](ARCHITECTURE.md#configuration-files) - Configuration
3. [ARCHITECTURE.md](ARCHITECTURE.md#future-enhancements) - Extension ideas

#### I want to **evaluate** the project
1. [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md#demo-results) - Test results
2. [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md#competition-readiness) - Readiness
3. [SYSTEM_DIAGRAM.md](SYSTEM_DIAGRAM.md) - Visual architecture

## 📊 Documentation Statistics

- **Total Documentation**: 6 files
- **Total Size**: 67.6KB
- **Code Coverage**: 81% (880 lines docs / 1080 lines code)
- **Languages**: Markdown
- **Diagrams**: ASCII art + text descriptions

## 🗺️ Navigation Map

```
INDEX.md (You are here)
│
├─┬─ README.md
│ └─► Quick overview → GETTING_STARTED.md
│
├─┬─ GETTING_STARTED.md
│ └─► Detailed guide → Run app.py
│
├─┬─ ARCHITECTURE.md
│ ├─► Technical deep-dive
│ ├─► SYSTEM_DIAGRAM.md (visual explanations)
│ └─► FILE_STRUCTURE.md (code organization)
│
├─┬─ PROJECT_SUMMARY.md
│ ├─► Complete status
│ ├─► Test results
│ └─► Competition readiness
│
├─┬─ SYSTEM_DIAGRAM.md
│ ├─► Architecture diagrams
│ ├─► Data flow charts
│ └─► Component interactions
│
└─┬─ FILE_STRUCTURE.md
  └─► Code organization details
```

## 🎓 Learning Paths

### Quick Demo (5 minutes)
1. Read: [README.md](README.md)
2. Run: `python setup_demo.py`
3. View: Demo output

### Full Understanding (30 minutes)
1. [README.md](README.md) - Overview
2. [SYSTEM_DIAGRAM.md](SYSTEM_DIAGRAM.md) - Visual walkthrough
3. [GETTING_STARTED.md](GETTING_STARTED.md) - Usage
4. [ARCHITECTURE.md](ARCHITECTURE.md) - Technical details

### Deep Dive (1 hour)
1. All documentation files
2. Run system and experiment
3. Read source code with [FILE_STRUCTURE.md](FILE_STRUCTURE.md)
4. Review [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) for decisions

## 🔧 Quick Commands Reference

```bash
# Setup
pip install chromadb sentence-transformers pypdf python-docx streamlit tiktoken openai
python setup_demo.py

# Run
streamlit run app.py

# Test
python -c "from backend.vector_store import VectorStore; vs = VectorStore(); print(vs.get_collection_info())"

# Demo
python setup_demo.py
```

## 💡 Key Concepts

### RAG (Retrieval-Augmented Generation)
- Combines vector search with LLM generation
- Ensures answers from verified documents
- See: [ARCHITECTURE.md](ARCHITECTURE.md#system-overview)

### Vector Database
- Stores document embeddings
- Enables semantic search
- See: [ARCHITECTURE.md](ARCHITECTURE.md#2-vector-store-backendvector_storepy)

### Semantic Search
- Finds meaning, not just keywords
- Uses cosine similarity
- See: [SYSTEM_DIAGRAM.md](SYSTEM_DIAGRAM.md#search-flow-in-detail)

## 🆘 Need Help?

1. **Installation issues** → [GETTING_STARTED.md](GETTING_STARTED.md#troubleshooting)
2. **Understanding code** → [FILE_STRUCTURE.md](FILE_STRUCTURE.md)
3. **Architecture questions** → [ARCHITECTURE.md](ARCHITECTURE.md)
4. **Feature questions** → [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)

## 📝 Document Checklist

When exploring the project, use this checklist:

- [ ] Read README.md for overview
- [ ] Review SYSTEM_DIAGRAM.md for visualization
- [ ] Read GETTING_STARTED.md for setup
- [ ] Run setup_demo.py to see it work
- [ ] Read ARCHITECTURE.md for details
- [ ] Check FILE_STRUCTURE.md for code layout
- [ ] Review PROJECT_SUMMARY.md for status
- [ ] Try running `streamlit run app.py`
- [ ] Add your own documents and test

## 🎯 Most Important Documents

**Top 3 Must-Read:**
1. **[README.md](README.md)** - What is Campus Compass?
2. **[SYSTEM_DIAGRAM.md](SYSTEM_DIAGRAM.md)** - How does it work?
3. **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - What's delivered?

## 🌟 Features Highlight

After reading the docs, you'll understand:
- ✅ RAG architecture implementation
- ✅ Vector database integration
- ✅ Multi-document synthesis
- ✅ TL;DR summarization
- ✅ Deadline alerts
- ✅ Source citation
- ✅ Retrieval-only mode
- ✅ Extensible design

---

**Ready to explore?** Start with [README.md](README.md) or jump to [SYSTEM_DIAGRAM.md](SYSTEM_DIAGRAM.md) for visual understanding!

