"""
RAG (Retrieval Augmented Generation) Engine for first aid knowledge
"""
from typing import List, Dict, Any, Tuple
from backend.utils.chunker import chunk_text, split_by_sentences
import os


class RAGEngine:
    """RAG Engine for retrieving and augmenting first aid information"""
    
    def __init__(self, knowledge_base_path: str = "backend/data/first_aid.txt"):
        """
        Initialize RAG Engine
        
        Args:
            knowledge_base_path: Path to first aid knowledge base
        """
        self.knowledge_base_path = knowledge_base_path
        self.chunks = []
        self.load_knowledge_base()
    
    def load_knowledge_base(self) -> None:
        """Load and chunk the knowledge base"""
        try:
            if os.path.exists(self.knowledge_base_path):
                with open(self.knowledge_base_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Split by major sections
                sections = content.split('---')
                
                for section in sections:
                    # Chunk each section
                    section_chunks = split_by_sentences(section, max_length=1000)
                    self.chunks.extend(section_chunks)
            else:
                print(f"Warning: Knowledge base not found at {self.knowledge_base_path}")
        
        except Exception as e:
            print(f"Error loading knowledge base: {str(e)}")
    
    def retrieve_relevant_info(self, query: str, top_k: int = 3) -> List[str]:
        """
        Retrieve relevant information for a query
        
        Args:
            query: Search query
            top_k: Number of top results to return
        
        Returns:
            List of relevant text chunks
        """
        if not self.chunks:
            return []
        
        # Calculate similarity scores
        query_lower = query.lower()
        scored_chunks = []
        
        for chunk in self.chunks:
            score = self._calculate_similarity(query_lower, chunk.lower())
            if score > 0:
                scored_chunks.append((score, chunk))
        
        # Sort by score and return top k
        scored_chunks.sort(reverse=True, key=lambda x: x[0])
        return [chunk for _, chunk in scored_chunks[:top_k]]
    
    def _calculate_similarity(self, query: str, text: str) -> float:
        """
        Calculate similarity between query and text
        Simple keyword matching approach
        
        Args:
            query: Search query
            text: Text to compare
        
        Returns:
            Similarity score (0-1)
        """
        query_words = set(query.split())
        text_words = set(text.split())
        
        # Remove common stop words
        stop_words = {'the', 'a', 'an', 'and', 'or', 'in', 'on', 'at', 'to', 'for', 'of', 'is', 'are', 'be', 'was'}
        query_words = query_words - stop_words
        text_words = text_words - stop_words
        
        if not query_words:
            return 0
        
        # Calculate Jaccard similarity
        intersection = len(query_words & text_words)
        union = len(query_words | text_words)
        
        return intersection / union if union > 0 else 0
    
    def augment_response(self, injury_type: str, base_response: str) -> str:
        """
        Augment response with relevant knowledge base information
        
        Args:
            injury_type: Type of injury
            base_response: Base response to augment
        
        Returns:
            Augmented response
        """
        relevant_info = self.retrieve_relevant_info(injury_type, top_k=2)
        
        if relevant_info:
            augmented = base_response + "\n\nAdditional Information from Knowledge Base:\n"
            for info in relevant_info:
                augmented += f"\n{info}\n"
            return augmented
        
        return base_response
    
    def get_first_aid_by_type(self, injury_type: str) -> Dict[str, Any]:
        """
        Get first aid information by injury type
        
        Args:
            injury_type: Type of injury
        
        Returns:
            First aid information
        """
        relevant_chunks = self.retrieve_relevant_info(injury_type, top_k=5)
        
        return {
            "injury_type": injury_type,
            "information": relevant_chunks,
            "summary": self._summarize_chunks(relevant_chunks)
        }
    
    def _summarize_chunks(self, chunks: List[str]) -> str:
        """Summarize retrieved chunks"""
        if not chunks:
            return "No information found."
        
        summary = " ".join(chunks[:2])  # Simple summary of first 2 chunks
        return summary[:500]  # Limit to 500 chars
