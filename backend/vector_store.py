"""
Vector Store Management
Handles embedding generation and vector database operations
"""

import os
import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer
from typing import List, Dict, Optional
from pathlib import Path
from backend.document_processor import DocumentProcessor


class VectorStore:
    """Manage vector database for document embeddings"""
    
    def __init__(
        self, 
        collection_name: str = "campus_documents",
        embedding_model: str = "all-MiniLM-L6-v2",
        persist_directory: str = "./vector_db"
    ):
        """
        Initialize the vector store
        
        Args:
            collection_name: Name of the ChromaDB collection
            embedding_model: Name of the sentence transformer model
            persist_directory: Directory to persist the vector database
        """
        self.collection_name = collection_name
        self.persist_directory = persist_directory
        self.embedding_model = SentenceTransformer(embedding_model)
        
        # Initialize ChromaDB with persistence
        self.client = chromadb.PersistentClient(
            path=persist_directory
        )
        
        # Get or create collection
        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            metadata={"hnsw:space": "cosine"}
        )
    
    def generate_embeddings(self, texts: List[str]) -> List[List[float]]:
        """
        Generate embeddings for texts
        
        Args:
            texts: List of text strings
            
        Returns:
            List of embedding vectors
        """
        embeddings = self.embedding_model.encode(
            texts,
            show_progress_bar=True,
            normalize_embeddings=True
        )
        return embeddings.tolist()
    
    def add_documents(self, chunks: List[Dict]) -> None:
        """
        Add document chunks to the vector database
        
        Args:
            chunks: List of chunk dictionaries with 'text' and 'metadata'
        """
        if not chunks:
            print("No chunks to add")
            return
        
        # Extract texts and metadata
        texts = [chunk['text'] for chunk in chunks]
        metadatas = [chunk['metadata'] for chunk in chunks]
        
        # Generate embeddings
        print(f"Generating embeddings for {len(texts)} chunks...")
        embeddings = self.generate_embeddings(texts)
        
        # Generate IDs
        ids = [f"{metadata['source']}_chunk_{metadata['chunk_index']}" 
               for metadata in metadatas]
        
        # Add to collection
        try:
            self.collection.add(
                embeddings=embeddings,
                documents=texts,
                metadatas=metadatas,
                ids=ids
            )
            print(f"Successfully added {len(chunks)} chunks to vector database")
            # Persist is deprecated in newer versions - data auto-persists
        except Exception as e:
            print(f"Error adding documents: {e}")
    
    def search(
        self, 
        query: str, 
        n_results: int = 5,
        filter_dict: Optional[Dict] = None
    ) -> List[Dict]:
        """
        Search for similar documents
        
        Args:
            query: Search query text
            n_results: Number of results to return
            filter_dict: Optional metadata filters
            
        Returns:
            List of search results with documents, distances, and metadata
        """
        # Generate query embedding
        query_embedding = self.generate_embeddings([query])[0]
        
        # Perform search
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results,
            where=filter_dict if filter_dict else None
        )
        
        # Format results
        formatted_results = []
        if results['documents'] and len(results['documents'][0]) > 0:
            for i in range(len(results['documents'][0])):
                formatted_results.append({
                    'text': results['documents'][0][i],
                    'distance': results['distances'][0][i],
                    'metadata': results['metadatas'][0][i]
                })
        
        return formatted_results
    
    def get_collection_info(self) -> Dict:
        """Get information about the vector database collection"""
        count = self.collection.count()
        return {
            'collection_name': self.collection_name,
            'total_documents': count,
            'embedding_model': self.embedding_model.get_sentence_embedding_dimension()
        }
    
    def clear_collection(self) -> None:
        """Clear all documents from the collection"""
        self.client.delete_collection(name=self.collection_name)
        self.collection = self.client.get_or_create_collection(
            name=self.collection_name,
            metadata={"hnsw:space": "cosine"}
        )
        print("Collection cleared")
    
    def rebuild_index(self, documents_directory: str) -> None:
        """
        Rebuild the entire vector index from documents
        
        Args:
            documents_directory: Path to directory containing documents
        """
        print("Starting to rebuild vector index...")
        
        # Clear existing collection
        self.clear_collection()
        
        # Process all documents
        processor = DocumentProcessor()
        all_chunks = processor.process_directory(documents_directory)
        
        # Add to vector database
        if all_chunks:
            self.add_documents(all_chunks)
            print("Vector index rebuilt successfully")
        else:
            print("No documents found to index")


if __name__ == "__main__":
    # Example usage
    import sys
    
    vector_store = VectorStore()
    
    if len(sys.argv) > 1:
        if sys.argv[1] == "rebuild":
            documents_dir = sys.argv[2] if len(sys.argv) > 2 else "documents/"
            vector_store.rebuild_index(documents_dir)
        elif sys.argv[1] == "info":
            info = vector_store.get_collection_info()
            print(info)
        elif sys.argv[1] == "search":
            query = " ".join(sys.argv[2:])
            results = vector_store.search(query)
            for i, result in enumerate(results, 1):
                print(f"\nResult {i}:")
                print(f"Source: {result['metadata']['source']}")
                print(f"Text: {result['text'][:200]}...")
    else:
        print("Usage:")
        print("  python vector_store.py rebuild [documents_directory]")
        print("  python vector_store.py info")
        print("  python vector_store.py search <query>")

