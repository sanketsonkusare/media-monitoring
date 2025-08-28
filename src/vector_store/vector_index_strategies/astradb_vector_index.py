from base import VectorIndexStrategy
from langchain_astradb import AstraDBVectorStore
# from llama_index.core import StorageContext, VectorStoreIndex
from typing import List
import os

class AstraDBVectorIndex(VectorIndexStrategy):
    def __init__(self, ASTRA_DB_APPLICATION_TOKEN, ASTRA_DB_API_ENDPOINT,ASTRA_DB_COLLECTION_NAME,embeddings):
        self.embeddings = embeddings
        self._collection = AstraDBVectorStore(
            token=ASTRA_DB_APPLICATION_TOKEN,
            api_endpoint=ASTRA_DB_API_ENDPOINT,
            collection_name=ASTRA_DB_COLLECTION_NAME,
            embedding=self.embeddings,
        )
        
    def create_or_load_vectorstore(self, documents=None):
        self.vector_store.aadd_documents(documents)
        
    def query(self, text: List[float], top_k: int) -> List[str]:
        results = self.astra_db.vector_store.similarity_search(text, top_k=3)