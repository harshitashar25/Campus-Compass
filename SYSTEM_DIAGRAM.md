# Campus Compass - System Diagram

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        USER INTERFACE                            │
│                         (Streamlit App)                          │
│                                                                   │
│  ┌──────────────────────────┐  ┌──────────────────────────┐    │
│  │   Chat Interface         │  │   Deadline Alerts         │    │
│  │   - Query Input          │  │   - Event Tracking        │    │
│  │   - Response Display     │  │   - Reminders             │    │
│  │   - Source Citations     │  │   - Calendar Integration  │    │
│  └──────────────────────────┘  └──────────────────────────┘    │
└─────────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│                        RAG PIPELINE                              │
│                                                                   │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  1. Query Processing                                     │   │
│  │     Input: "What's the fine for late library books?"    │   │
│  └─────────────────────────────────────────────────────────┘   │
│                                │                                 │
│                                ▼                                 │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  2. Context Retrieval                                    │   │
│  │     - Generate query embedding                          │   │
│  │     - Search vector database                            │   │
│  │     - Retrieve top-k chunks                             │   │
│  └─────────────────────────────────────────────────────────┘   │
│                                │                                 │
│                                ▼                                 │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  3. Answer Generation                                   │   │
│  │     - Format context                                    │   │
│  │     - Call LLM (optional)                              │   │
│  │     - Extract sources                                  │   │
│  └─────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│                     VECTOR DATABASE                              │
│                        (ChromaDB)                                │
│                                                                   │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  Collection: campus_documents                            │   │
│  │                                                           │   │
│  │  ┌──────────────┬──────────────┬───────────────────┐   │   │
│  │  │  ID          │  Embedding   │  Document         │   │   │
│  │  ├──────────────┼──────────────┼───────────────────┤   │   │
│  │  │  doc1_ch0    │  [384-dim]   │  "Library fine..."│   │   │
│  │  │  doc1_ch1    │  [384-dim]   │  "Late fees..."   │   │   │
│  │  │  doc2_ch0    │  [384-dim]   │  "Calendar..."    │   │   │
│  │  │  ...         │  ...         │  ...              │   │   │
│  │  └──────────────┴──────────────┴───────────────────┘   │   │
│  └─────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
                                ▲
                                │
┌─────────────────────────────────────────────────────────────────┐
│                   DOCUMENT PROCESSING                            │
│                                                                   │
│  PDF/DOCX/TXT  ──►  Parse  ──►  Chunk  ──►  Embed  ──►  Store  │
│                                                                   │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  Input Documents                                        │   │
│  │  • student_handbook.pdf                                 │   │
│  │  • academic_calendar.docx                               │   │
│  │  • library_rules.txt                                    │   │
│  └─────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
```

## Data Flow Diagram

```
┌────────────────┐
│   User Query   │
│ "Late library  │
│   fine?"       │
└────────┬───────┘
         │
         ▼
┌────────────────────────────────────────────────────┐
│            QUERY EMBEDDING                         │
│  Text → all-MiniLM-L6-v2 → [384-dim vector]      │
└────────────────────┬──────────────────────────────┘
                     │
                     ▼
┌────────────────────────────────────────────────────┐
│         VECTOR SIMILARITY SEARCH                   │
│                                                     │
│  Query Vector                                      │
│    ↓                                               │
│  Cosine Similarity                                │
│    ↓                                               │
│  Top 5 Chunks                                     │
└────────────────────┬──────────────────────────────┘
                     │
                     ▼
┌────────────────────────────────────────────────────┐
│        CONTEXT RETRIEVAL & FORMATTING              │
│                                                     │
│  Chunk 1: [Document 1 - library_regulations.txt]  │
│  "Circulating Books - Fine: $0.50 per day..."     │
│                                                     │
│  Chunk 2: [Document 2 - library_regulations.txt]  │
│  "Maximum fine: $25.00 per item..."               │
└────────────────────┬──────────────────────────────┘
                     │
                     ▼
┌────────────────────────────────────────────────────┐
│         ANSWER GENERATION (Optional)               │
│                                                     │
│  Mode 1: LLM (GPT-4)                              │
│  - Prompts with context                            │
│  - Generates natural language answer               │
│  - Cites sources                                   │
│                                                     │
│  Mode 2: Retrieval-Only                           │
│  - Returns top chunk directly                      │
│  - No API costs                                    │
└────────────────────┬──────────────────────────────┘
                     │
                     ▼
┌────────────────────────────────────────────────────┐
│              FINAL RESPONSE                        │
│                                                     │
│  Answer: "The fine for a late library book is..." │
│                                                     │
│  Sources:                                          │
│  • library_regulations.txt                         │
└────────────────────┬──────────────────────────────┘
                     │
                     ▼
┌────────────────┐
│  User Display  │
└────────────────┘
```

## Component Interaction

```
┌──────────────────┐
│  document_       │
│  processor.py    │◄─────┐
└────────┬─────────┘      │
         │                │
         ▼                │
┌──────────────────┐      │
│  vector_         │      │
│  store.py        │      │
└────────┬─────────┘      │
         │                │
         ▼                │
┌──────────────────┐      │
│  rag_            │◄─────┼────┐
│  pipeline.py     │      │    │
└────────┬─────────┘      │    │
         │                │    │
         ▼                │    │
┌──────────────────┐      │    │
│  alerts.py       │      │    │
│                  │      │    │
│  (Date           │      │    │
│   Extraction)    │      │    │
└──────────────────┘      │    │
                          │    │
         ┌────────────────┘    │
         │                     │
         ▼                     │
┌──────────────────┐          │
│  app.py          │          │
│  (Streamlit UI)  │          │
│                  │          │
│  • Chat          │          │
│  • Alerts        │          │
│  • Sources       │          │
└──────────────────┘          │
                              │
         ┌────────────────────┘
         │
         ▼
┌──────────────────┐
│  Documents       │
│  Directory       │
│                  │
│  • PDF           │
│  • DOCX          │
│  • TXT           │
└──────────────────┘
```

## System Layers

```
┌─────────────────────────────────────────────────────────────┐
│                     PRESENTATION LAYER                       │
│  • Streamlit Web Interface                                   │
│  • Chat UI                                                   │
│  • Deadline Sidebar                                          │
│  • Source Displays                                           │
└─────────────────────────────────────────────────────────────┘
                              ↕
┌─────────────────────────────────────────────────────────────┐
│                     APPLICATION LAYER                        │
│  • RAG Pipeline Orchestration                                │
│  • Query Processing                                          │
│  • Response Formatting                                       │
│  • Alert Generation                                          │
└─────────────────────────────────────────────────────────────┘
                              ↕
┌─────────────────────────────────────────────────────────────┐
│                      SERVICE LAYER                           │
│  • Document Processing                                       │
│  • Embedding Generation                                      │
│  • Vector Search                                             │
│  • LLM Integration                                           │
└─────────────────────────────────────────────────────────────┘
                              ↕
┌─────────────────────────────────────────────────────────────┐
│                       DATA LAYER                             │
│  • ChromaDB Vector Store                                     │
│  • Document Storage                                          │
│  • Metadata Management                                       │
└─────────────────────────────────────────────────────────────┘
```

## Technology Stack Visualization

```
┌─────────────────────────────────────────────────────────────┐
│                      USER FACE                                │
│  ┌────────────────────────────────────────────────────┐     │
│  │            Streamlit Web Interface                 │     │
│  │  • Streamlit 1.28+                                │     │
│  │  • React-based UI                                 │     │
│  └────────────────────────────────────────────────────┘     │
└─────────────────────────────────────────────────────────────┘
                            ↕
┌─────────────────────────────────────────────────────────────┐
│                    APPLICATION LOGIC                          │
│  ┌────────────────────────────────────────────────────┐     │
│  │  Python Backend (3.10+)                           │     │
│  │  • RAG Pipeline                                   │     │
│  │  • Document Processing                            │     │
│  │  • Alert System                                  │     │
│  └────────────────────────────────────────────────────┘     │
└─────────────────────────────────────────────────────────────┘
         ↕                          ↕                  ↕
┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐
│  ChromaDB        │  │  OpenAI API      │  │  Transformers    │
│  • Vector DB     │  │  • GPT-4 Turbo   │  │  • Embeddings    │
│  • Semantic      │  │  • Chat Complet. │  │  • all-MiniLM    │
│    Search        │  │                  │  │    L6-v2         │
└──────────────────┘  └──────────────────┘  └──────────────────┘
         ↕
┌─────────────────────────────────────────────────────────────┐
│                      DATA SOURCES                             │
│  ┌────────────────────────────────────────────────────┐     │
│  │  Documents (PDF/DOCX/TXT)                          │     │
│  │  • PyPDF, python-docx                              │     │
│  │  • Text extraction                                 │     │
│  │  • Chunk processing                                │     │
│  └────────────────────────────────────────────────────┘     │
└─────────────────────────────────────────────────────────────┘
```

## Search Flow in Detail

```
┌──────────────────────────────────────────────────────────┐
│                    INPUT: USER QUERY                       │
│           "What's the fine for a late library book?"      │
└──────────────────────────────────────────────────────────┘
                            │
                            ▼
┌──────────────────────────────────────────────────────────┐
│              STEP 1: TOKENIZATION & EMBEDDING              │
│                                                            │
│  1. Tokenize: ["What", "'s", "the", "fine", "for"...]    │
│  2. Transform via: all-MiniLM-L6-v2                       │
│  3. Output: [0.024, -0.187, 0.543, ..., 0.891]          │
│     (384-dimensional vector)                              │
└──────────────────────────────────────────────────────────┘
                            │
                            ▼
┌──────────────────────────────────────────────────────────┐
│           STEP 2: VECTOR DATABASE SEARCH                   │
│                                                            │
│  Query Vector → ChromaDB Query                            │
│                                                            │
│  ┌──────────────────────────────────────────────────┐    │
│  │  Cosine Similarity Calculation                   │    │
│  │                                                   │    │
│  │  DB Chunk 1: 0.87 (high match)                   │    │
│  │  DB Chunk 2: 0.82 (high match)                   │    │
│  │  DB Chunk 3: 0.45 (low match)                    │    │
│  │  DB Chunk 4: 0.78 (good match)                   │    │
│  │  DB Chunk 5: 0.41 (low match)                    │    │
│  └──────────────────────────────────────────────────┘    │
│                                                            │
│  Select Top 5: Chunks 1, 2, 4                             │
└──────────────────────────────────────────────────────────┘
                            │
                            ▼
┌──────────────────────────────────────────────────────────┐
│              STEP 3: CONTEXT AGGREGATION                   │
│                                                            │
│  Retrieved Chunks:                                        │
│  ┌────────────────────────────────────────────────────┐   │
│  │ Chunk 1: "Circulating Books - Fine: $0.50 per     │   │
│  │          day per item. Maximum fine: $25.00..."   │   │
│  │ Source: library_regulations.txt, Chunk 0          │   │
│  ├────────────────────────────────────────────────────┤   │
│  │ Chunk 2: "Late Fines and Fees - Books: $0.50      │   │
│  │          per day. Grace period: First 3 days..."  │   │
│  │ Source: library_regulations.txt, Chunk 1          │   │
│  └────────────────────────────────────────────────────┘   │
└──────────────────────────────────────────────────────────┘
                            │
                            ▼
┌──────────────────────────────────────────────────────────┐
│         STEP 4: LLM GENERATION (If Configured)            │
│                                                            │
│  System Prompt: "You are Campus Compass..."              │
│  + Context String (from Step 3)                           │
│  + User Query                                             │
│                                                            │
│  → GPT-4 generates:                                       │
│  "The fine for a late library book is $0.50 per day      │
│   per item, with a maximum fine of $25.00. There is a    │
│   3-day grace period before fines begin accruing."       │
│                                                            │
│  Sources: library_regulations.txt                         │
└──────────────────────────────────────────────────────────┘
                            │
                            ▼
┌──────────────────────────────────────────────────────────┐
│                    OUTPUT: TO USER                         │
│  Answer + Sources displayed in chat interface              │
└──────────────────────────────────────────────────────────┘
```

## Alert System Flow

```
┌──────────────────────────────────────────────────────────┐
│              TRIGGER: "Check Deadlines" Click             │
└──────────────────────────────────────────────────────────┘
                            │
                            ▼
┌──────────────────────────────────────────────────────────┐
│          STEP 1: RETRIEVE CALENDAR DOCUMENTS               │
│                                                            │
│  Query: "What are the important dates and deadlines?"    │
│  → Search vector database                                 │
│  → Retrieve relevant chunks from academic calendar         │
└──────────────────────────────────────────────────────────┘
                            │
                            ▼
┌──────────────────────────────────────────────────────────┐
│          STEP 2: EXTRACT DATES FROM TEXT                   │
│                                                            │
│  Patterns:                                                │
│  • "Monday, January 15, 2024"                            │
│  • "01/15/2024"                                          │
│  • "January 15, 2024"                                    │
│                                                            │
│  Extracted: [Date objects]                               │
└──────────────────────────────────────────────────────────┘
                            │
                            ▼
┌──────────────────────────────────────────────────────────┐
│              STEP 3: CATEGORIZE EVENTS                     │
│                                                            │
│  Keywords:                                                │
│  • "registration, enroll" → REGISTRATION                 │
│  • "payment, fee, tuition" → PAYMENT                     │
│  • "exam, test, final" → EXAM                           │
│  • "holiday, break" → HOLIDAY                           │
└──────────────────────────────────────────────────────────┘
                            │
                            ▼
┌──────────────────────────────────────────────────────────┐
│         STEP 4: FILTER UPCOMING EVENTS                     │
│                                                            │
│  • Calculate: Days until event                           │
│  • Filter: Next 30 days                                  │
│  • Sort: By date ascending                               │
└──────────────────────────────────────────────────────────┘
                            │
                            ▼
┌──────────────────────────────────────────────────────────┐
│            STEP 5: FORMAT & DISPLAY                        │
│                                                            │
│  ┌────────────────────────────────────────────────────┐   │
│  │ January 13, 2025 (120 days)                       │   │
│  │ First day of Spring semester classes              │   │
│  │ Type: ACADEMIC                                    │   │
│  └────────────────────────────────────────────────────┘   │
│                                                            │
│  ┌────────────────────────────────────────────────────┐   │
│  │ March 17, 2025 (63 days)                          │   │
│  │ Spring Break begins                               │   │
│  │ Type: HOLIDAY                                     │   │
│  └────────────────────────────────────────────────────┘   │
└──────────────────────────────────────────────────────────┘
```

## System State Diagram

```
        [Start]
          │
          ▼
   ┌─────────────────┐
   │  Initialize App │
   └────────┬────────┘
            │
            ▼
   ┌──────────────────┐
   │ Load Vector Store│
   └────────┬─────────┘
            │
     ┌──────┴───────┐
     │              │
     ▼              ▼
┌─────────┐   ┌─────────────┐
│ Empty?  │   │ Has Data    │
└────┬────┘   └──────┬──────┘
     │               │
     ▼               ▼
┌─────────┐   ┌─────────────┐
│  Error  │   │ Ready State │
└────┬────┘   └──────┬──────┘
     │               │
     ▼               ▼
  [Exit]       ┌──────────────┐
               │ Wait for User│
               │  Query       │
               └──────┬───────┘
                      │
                      ▼
             ┌──────────────┐
             │ Process Query│
             └──────┬───────┘
                    │
                    ▼
            ┌──────────────┐
            │ Return Answer│
            └──────┬───────┘
                   │
                   ▼
           ┌──────────────┐
           │ Reset to Wait│
           └──────┬───────┘
                  │
                  ▼
           ┌──────────────┐
           │   [Continue] │
           └──────────────┘
```

## Deployment Architecture (Future)

```
                    ┌─────────────────┐
                    │   Load Balancer │
                    └────────┬────────┘
                             │
           ┌─────────────────┼─────────────────┐
           │                 │                 │
           ▼                 ▼                 ▼
    ┌──────────┐      ┌──────────┐      ┌──────────┐
    │  App 1   │      │  App 2   │      │  App 3   │
    │ Streamlit│      │ Streamlit│      │ Streamlit│
    └─────┬────┘      └─────┬────┘      └─────┬────┘
          │                 │                 │
          └─────────┬───────┴────────┬────────┘
                    │                │
                    ▼                ▼
          ┌────────────────┐  ┌─────────────┐
          │  Shared Chroma │  │   OpenAI    │
          │     DB         │  │     API     │
          └────────────────┘  └─────────────┘
                    │
                    ▼
          ┌────────────────┐
          │  Object Storage│
          │  (Documents)   │
          └────────────────┘
```

## Conclusion

This diagram shows Campus Compass as a modular, scalable RAG system with clear separation of concerns:
- **User Interface**: Streamlit web app
- **Processing**: RAG pipeline
- **Storage**: ChromaDB vector database
- **Intelligence**: Sentence transformers + optional LLM
- **Features**: Alerts, summarization, multi-doc synthesis

The architecture supports both retrieval-only and full LLM modes, making it cost-effective and flexible.

