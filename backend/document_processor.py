"""
Document Processing Pipeline
Handles ingestion and processing of various document formats
"""

import os
from typing import List, Dict
from pathlib import Path
import pypdf
from docx import Document
import tiktoken


class DocumentProcessor:
    """Process and chunk documents for RAG"""
    
    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        """
        Initialize the document processor
        
        Args:
            chunk_size: Maximum number of tokens per chunk
            chunk_overlap: Number of overlapping tokens between chunks
        """
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.encoding = tiktoken.get_encoding("cl100k_base")
    
    def load_document(self, file_path: str) -> str:
        """
        Load a document based on its extension
        
        Args:
            file_path: Path to the document
            
        Returns:
            Extracted text content
        """
        file_path = Path(file_path)
        extension = file_path.suffix.lower()
        
        if extension == '.pdf':
            return self._load_pdf(file_path)
        elif extension in ['.docx', '.doc']:
            return self._load_docx(file_path)
        elif extension == '.txt':
            return self._load_txt(file_path)
        else:
            raise ValueError(f"Unsupported file format: {extension}")
    
    def _load_pdf(self, file_path: Path) -> str:
        """Extract text from PDF file"""
        text = ""
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = pypdf.PdfReader(file)
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
        except Exception as e:
            print(f"Error reading PDF {file_path}: {e}")
        return text
    
    def _load_docx(self, file_path: Path) -> str:
        """Extract text from DOCX file"""
        text = ""
        try:
            doc = Document(file_path)
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
        except Exception as e:
            print(f"Error reading DOCX {file_path}: {e}")
        return text
    
    def _load_txt(self, file_path: Path) -> str:
        """Load text from TXT file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                return file.read()
        except Exception as e:
            print(f"Error reading TXT {file_path}: {e}")
            return ""
    
    def chunk_text(self, text: str, metadata: Dict) -> List[Dict]:
        """
        Split text into chunks with metadata
        
        Args:
            text: Text content to chunk
            metadata: Metadata about the document
            
        Returns:
            List of chunk dictionaries with text and metadata
        """
        # Tokenize the text
        tokens = self.encoding.encode(text)
        
        chunks = []
        i = 0
        
        while i < len(tokens):
            # Extract chunk tokens
            chunk_tokens = tokens[i:i + self.chunk_size]
            chunk_text = self.encoding.decode(chunk_tokens)
            
            # Create chunk with metadata
            chunk = {
                'text': chunk_text.strip(),
                'metadata': {
                    **metadata,
                    'chunk_index': len(chunks),
                    'total_chunks': 0  # Will be updated later
                }
            }
            chunks.append(chunk)
            
            # Move to next chunk with overlap
            i += self.chunk_size - self.chunk_overlap
        
        # Update total chunks
        for chunk in chunks:
            chunk['metadata']['total_chunks'] = len(chunks)
        
        return chunks
    
    def process_document(self, file_path: str) -> List[Dict]:
        """
        Process a complete document: load and chunk
        
        Args:
            file_path: Path to the document
            
        Returns:
            List of chunks with metadata
        """
        # Extract metadata from file path
        path = Path(file_path)
        metadata = {
            'source': path.name,
            'source_path': str(path),
            'document_type': path.suffix.lower()
        }
        
        # Load and chunk
        text = self.load_document(file_path)
        chunks = self.chunk_text(text, metadata)
        
        print(f"Processed {path.name}: {len(chunks)} chunks created")
        return chunks
    
    def process_directory(self, directory: str) -> List[Dict]:
        """
        Process all supported documents in a directory
        
        Args:
            directory: Path to directory containing documents
            
        Returns:
            List of all chunks from all documents
        """
        all_chunks = []
        supported_extensions = ['.pdf', '.docx', '.doc', '.txt']
        
        directory_path = Path(directory)
        
        for file_path in directory_path.rglob("*"):
            if file_path.is_file() and file_path.suffix.lower() in supported_extensions:
                try:
                    chunks = self.process_document(str(file_path))
                    all_chunks.extend(chunks)
                except Exception as e:
                    print(f"Failed to process {file_path}: {e}")
        
        print(f"Total chunks processed: {len(all_chunks)}")
        return all_chunks


if __name__ == "__main__":
    # Example usage
    processor = DocumentProcessor()
    
    # Process a single document
    # chunks = processor.process_document("documents/handbook.pdf")
    
    # Process all documents in a directory
    # chunks = processor.process_directory("documents/")

