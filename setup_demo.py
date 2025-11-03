#!/usr/bin/env python3
"""
Setup script to initialize and demonstrate Campus Compass
"""

import os
from pathlib import Path
from backend.vector_store import VectorStore
from backend.rag_pipeline import RAGPipeline
from backend.alerts import AlertSystem


def main():
    """Main setup and demo function"""
    
    print("=" * 70)
    print("CAMPUS COMPASS - Setup and Demonstration")
    print("=" * 70)
    print()
    
    # Check if documents directory exists
    docs_dir = Path("documents")
    if not docs_dir.exists():
        print("❌ Documents directory not found!")
        print("Please add college documents to the 'documents/' folder.")
        return
    
    # Count documents
    docs = list(docs_dir.glob("*.txt")) + list(docs_dir.glob("*.pdf")) + list(docs_dir.glob("*.docx"))
    print(f"📚 Found {len(docs)} document(s) in documents/ directory")
    print()
    
    if len(docs) == 0:
        print("❌ No documents found to process!")
        print("Please add documents to the 'documents/' folder.")
        return
    
    # Initialize vector store and rebuild index
    print("🔨 Building vector index...")
    print("-" * 70)
    
    try:
        vector_store = VectorStore()
        vector_store.rebuild_index("documents/")
        print()
        
        # Display collection info
        info = vector_store.get_collection_info()
        print("✅ Vector index built successfully!")
        print(f"   Total chunks indexed: {info['total_documents']}")
        print()
        
    except Exception as e:
        print(f"❌ Error building vector index: {e}")
        return
    
    # Initialize RAG pipeline
    print("🤖 Initializing RAG pipeline...")
    print("-" * 70)
    
    rag = RAGPipeline(vector_store)
    print("✅ RAG pipeline initialized!")
    print()
    
    # Demo queries
    print("=" * 70)
    print("DEMONSTRATION QUERIES")
    print("=" * 70)
    print()
    
    demo_queries = [
        "What's the fine for a late library book?",
        "When is the last day to drop a course in fall semester?",
        "What are the withdrawal deadlines?",
        "Summarize the plagiarism policy",
    ]
    
    for i, query in enumerate(demo_queries, 1):
        print(f"\n{'=' * 70}")
        print(f"Query {i}: {query}")
        print('=' * 70)
        print()
        
        try:
            # Determine if summary is needed
            if "summarize" in query.lower() or "summary" in query.lower():
                result = rag.summarize_policy(query, style="bullet")
                print("Answer:")
                print(result['summary'])
                print()
                if result['sources']:
                    print("Sources:")
                    for source in result['sources']:
                        print(f"  • {source}")
            else:
                result = rag.query(query)
                print("Answer:")
                print(result['answer'])
                print()
                if result['sources']:
                    print("Sources:")
                    for source in result['sources']:
                        print(f"  • {source}")
            
            print()
            
        except Exception as e:
            print(f"❌ Error processing query: {e}")
            print()
    
    # Demo alerts
    print("=" * 70)
    print("DEADLINE ALERTS")
    print("=" * 70)
    print()
    
    try:
        alerts = AlertSystem(rag)
        deadlines = alerts.get_upcoming_deadlines(days_ahead=120)
        
        if deadlines:
            print(f"Found {len(deadlines)} upcoming deadlines:\n")
            for i, deadline in enumerate(deadlines[:10], 1):  # Show top 10
                print(f"{i}. {deadline['date'].strftime('%B %d, %Y')} ({deadline['days_remaining']} days)")
                print(f"   {deadline['description'][:80]}")
                print(f"   Type: {deadline['event_type']}, Source: {deadline['source']}")
                print()
        else:
            print("No upcoming deadlines found in documents.")
    except Exception as e:
        print(f"⚠️  Error checking deadlines: {e}")
    
    # Final instructions
    print("=" * 70)
    print("SETUP COMPLETE!")
    print("=" * 70)
    print()
    print("✅ Campus Compass is ready to use!")
    print()
    print("Next steps:")
    print("1. Run the web interface:")
    print("   streamlit run app.py")
    print()
    print("2. Or use the Python API directly:")
    print("   python -c 'from backend.rag_pipeline import *; from backend.vector_store import *'")
    print()
    print("3. Add more documents to the 'documents/' folder")
    print("4. Rebuild index when you add new documents:")
    print("   python setup_demo.py")
    print()


if __name__ == "__main__":
    main()

