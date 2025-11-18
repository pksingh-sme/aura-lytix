from sentence_transformers import SentenceTransformer
from app.core.config import settings
from typing import List

class EmbeddingService:
    def __init__(self):
        # Load the sentence transformer model
        self.model = SentenceTransformer('all-mpnet-base-v2')
    
    def generate_embedding(self, text: str) -> List[float]:
        """
        Generate embedding for the given text.
        """
        embedding = self.model.encode(text)
        return embedding.tolist()
    
    def generate_embeddings_for_file(self, file_content: str) -> List[List[float]]:
        """
        Generate embeddings for a file's content.
        Split content into chunks and generate embeddings for each chunk.
        """
        # Split content into chunks (simplified implementation)
        chunks = self._split_content_into_chunks(file_content)
        
        # Generate embeddings for each chunk
        embeddings = []
        for chunk in chunks:
            embedding = self.generate_embedding(chunk)
            embeddings.append(embedding)
        
        return embeddings
    
    def _split_content_into_chunks(self, content: str, chunk_size: int = 512) -> List[str]:
        """
        Split content into chunks of specified size.
        """
        words = content.split()
        chunks = []
        current_chunk = []
        current_length = 0
        
        for word in words:
            if current_length + len(word) > chunk_size and current_chunk:
                chunks.append(" ".join(current_chunk))
                current_chunk = [word]
                current_length = len(word)
            else:
                current_chunk.append(word)
                current_length += len(word) + 1  # +1 for space
        
        if current_chunk:
            chunks.append(" ".join(current_chunk))
        
        return chunks