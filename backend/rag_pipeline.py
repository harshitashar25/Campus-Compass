"""
RAG Pipeline
Retrieval-Augmented Generation for answering questions
"""

import os
from typing import List, Dict
from backend.vector_store import VectorStore


class RAGPipeline:
    """Retrieval-Augmented Generation pipeline"""
    
    def __init__(
        self, 
        vector_store: VectorStore,
        llm_provider: str = "gemini"
    ):
        """
        Initialize RAG pipeline
        
        Args:
            vector_store: VectorStore instance
            llm_provider: LLM provider to use ("gemini" or "local")
        """
        self.vector_store = vector_store
        self.llm_provider = llm_provider
        
        if llm_provider == "gemini":
            try:
                import google.generativeai as genai
                api_key = os.getenv("GEMINI_API_KEY")
                if not api_key:
                    print("Gemini API key not found, using retrieval-only mode")
                    self.client = None
                    self.model = None
                else:
                    genai.configure(api_key=api_key)
                    self.client = genai
                    self.model = genai.GenerativeModel('gemini-2.0-flash-exp')
                    print("Using Google Gemini 2.0 Flash")
            except ImportError:
                print("google-generativeai not installed, falling back to no LLM")
                self.client = None
                self.model = None
            except Exception as e:
                print(f"Error initializing Gemini: {e}, using retrieval-only mode")
                self.client = None
                self.model = None
        else:
            self.client = None
            self.model = None
    
    def retrieve_context(self, query: str, n_results: int = 5) -> List[Dict]:
        """
        Retrieve relevant context from vector database
        
        Args:
            query: User query
            n_results: Number of results to retrieve
            
        Returns:
            List of relevant document chunks
        """
        results = self.vector_store.search(query, n_results=n_results)
        return results
    
    def format_context(self, results: List[Dict]) -> str:
        """
        Format retrieved results into context string
        
        Args:
            results: List of search results
            
        Returns:
            Formatted context string
        """
        if not results:
            return "No relevant context found."
        
        context_parts = []
        for i, result in enumerate(results, 1):
            source = result['metadata'].get('source', 'Unknown')
            text = result['text']
            context_parts.append(
                f"[Document {i} - {source}]\n{text}\n"
            )
        
        return "\n".join(context_parts)
    
    def generate_answer(
        self, 
        query: str, 
        context: str,
        use_citations: bool = True
    ) -> Dict:
        """
        Generate answer using LLM with retrieved context
        
        Args:
            query: User question
            context: Retrieved context from documents
            use_citations: Whether to include citations
            
        Returns:
            Dictionary with answer and metadata
        """
        if not self.client:
            # Fallback: return top result as answer
            return {
                'answer': context,
                'sources': [],
                'method': 'retrieval_only'
            }
        
        # Construct prompt
        system_prompt = """You are Campus Compass, an AI assistant that answers questions about college policies and information. 
Your primary role is to provide accurate, helpful answers based ONLY on the context provided below.

Instructions:
1. Answer the question using ONLY the information from the context provided
2. If the answer cannot be found in the context, say "I don't have this information in the available documents"
3. Be concise but complete
4. Cite your sources when providing specific facts or policies"""
        
        if use_citations:
            system_prompt += "\n5. At the end of your answer, cite sources (e.g., 'According to Student Handbook 2025...')"
        
        user_prompt = f"""Context:
{context}

Question: {query}

Please provide a clear and accurate answer based on the context above."""
        
        try:
            # Call Gemini API
            full_prompt = f"""{system_prompt}

{user_prompt}"""
            
            response = self.model.generate_content(
                full_prompt,
                generation_config={
                    'temperature': 0.1,
                    'max_output_tokens': 500
                }
            )
            
            answer = response.text
            
            # Extract sources from context
            sources = self._extract_sources(context)
            
            return {
                'answer': answer,
                'sources': sources,
                'method': 'rag_llm',
                'tokens_used': 0
            }
        
        except Exception as e:
            print(f"Error generating answer: {e}")
            return {
                'answer': "I apologize, but I encountered an error while generating the answer.",
                'sources': [],
                'method': 'error'
            }
    
    def _extract_sources(self, context: str) -> List[str]:
        """
        Extract unique source documents from context
        
        Args:
            context: Formatted context string
            
        Returns:
            List of unique source document names
        """
        import re
        sources = re.findall(r'\[Document \d+ - ([^\]]+)\]', context)
        return list(set(sources))
    
    def query(self, question: str, n_context: int = 5) -> Dict:
        """
        Complete RAG pipeline: retrieve + generate
        
        Args:
            question: User question
            n_context: Number of context chunks to retrieve
            
        Returns:
            Complete answer with sources and metadata
        """
        # Retrieve relevant context
        results = self.retrieve_context(question, n_results=n_context)
        
        # Format context
        context = self.format_context(results)
        
        # Generate answer
        answer_data = self.generate_answer(question, context)
        
        # Add retrieval metadata
        answer_data['retrieval_results'] = len(results)
        
        return answer_data
    
    def summarize_policy(self, query: str, style: str = "bullet") -> Dict:
        """
        Generate a TL;DR summary of a policy
        
        Args:
            query: Policy question (e.g., "Summarize plagiarism policy")
            style: Summary style ("bullet" or "paragraph")
            
        Returns:
            Summary with sources
        """
        # Retrieve relevant context
        results = self.retrieve_context(query, n_results=8)
        context = self.format_context(results)
        
        if not self.client:
            return {
                'summary': context[:500],
                'sources': self._extract_sources(context)
            }
        
        # Create summarization prompt
        style_instruction = "Provide a concise bullet-point summary" if style == "bullet" else "Provide a concise paragraph summary"
        
        system_prompt = f"""You are Campus Compass. Your task is to provide a {style_instruction} of college policies based on the context provided.

Guidelines:
- Focus on the most important points
- Use clear, simple language
- Organize information logically
- Cite the source document
- If information is not in the context, say so"""
        
        user_prompt = f"""Context:
{context}

Request: {query}

Please provide a clear and concise summary."""
        
        try:
            full_prompt = f"""{system_prompt}

{user_prompt}"""
            
            response = self.model.generate_content(
                full_prompt,
                generation_config={
                    'temperature': 0.2,
                    'max_output_tokens': 400
                }
            )
            
            summary = response.text
            sources = self._extract_sources(context)
            
            return {
                'summary': summary,
                'sources': sources,
                'style': style
            }
        
        except Exception as e:
            print(f"Error generating summary: {e}")
            return {
                'summary': context[:500],
                'sources': self._extract_sources(context)
            }


if __name__ == "__main__":
    # Example usage
    from backend.vector_store import VectorStore
    
    # Initialize components
    vs = VectorStore()
    rag = RAGPipeline(vs)
    
    # Test query
    question = "What are the library rules?"
    result = rag.query(question)
    
    print("Question:", question)
    print("\nAnswer:", result['answer'])
    print("\nSources:", result['sources'])

