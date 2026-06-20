from app.rag.chroma_client import ChromaClient
from app.rag.embedding_service import EmbeddingService

class ChromaRetriever:

    def __init__(self):

        self.client = (ChromaClient.get_client())

    def search_collection(self,collection_name: str,query: str,top_k: int = 5):

        try:
            collection = (self.
                          client
                          .get_collection(name=collection_name)
                          )

        except Exception:
            return []

        results = collection.query(query_embeddings=
                                   [EmbeddingService.generate_embedding(query)],
                                   n_results=top_k
                                   )

        return results["documents"][0]


    def search_multiple_collections(self,collections: list[str],query: str,top_k: int = 3):

        all_results = []

        for collection_name in collections:

            documents = (self.search_collection(collection_name,query,top_k))
            all_results.extend(documents)

        return all_results