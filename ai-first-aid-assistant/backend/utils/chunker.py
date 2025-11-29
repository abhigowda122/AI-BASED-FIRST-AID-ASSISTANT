"""
Text chunking utilities for RAG engine
"""
from typing import List


def chunk_text(text: str, chunk_size: int = 500, overlap: int = 100) -> List[str]:
    """
    Split text into overlapping chunks for RAG processing
    
    Args:
        text: The text to chunk
        chunk_size: Size of each chunk
        overlap: Number of characters to overlap between chunks
    
    Returns:
        List of text chunks
    """
    chunks = []
    start = 0
    
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk.strip())
        start = end - overlap
    
    return chunks


def split_by_sentences(text: str, max_length: int = 1000) -> List[str]:
    """
    Split text by sentences with maximum length constraint
    
    Args:
        text: The text to split
        max_length: Maximum length of each chunk
    
    Returns:
        List of sentence chunks
    """
    sentences = text.split(". ")
    chunks = []
    current_chunk = ""
    
    for sentence in sentences:
        if len(current_chunk) + len(sentence) + 2 <= max_length:
            current_chunk += sentence + ". "
        else:
            if current_chunk:
                chunks.append(current_chunk.strip())
            current_chunk = sentence + ". "
    
    if current_chunk:
        chunks.append(current_chunk.strip())
    
    return chunks
