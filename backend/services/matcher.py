from pinecone import Pinecone
from config import settings

# Initialize Pinecone
pc = Pinecone(api_key=settings.pinecone_api_key)
index = pc.Index(settings.pinecone_index_name)

class MatcherService:
    @staticmethod
    def get_matches(question_no: int, answer_text: str, category: str):
        # Prefix Padding Strategy for Thai text
        query_text = f"Perspective on {category}: {answer_text}"
        
        # Use Pinecone Inference API to embed and search in one go if possible, 
        # or embed first then search.
        embedding = pc.inference.embed(
            model="multilingual-e5-large",
            inputs=[query_text],
            parameters={"input_type": "query"}
        )
        
        results = index.query(
            vector=embedding[0].values,
            top_k=5,
            filter={"question_no": question_no},
            include_metadata=True
        )
        return results
