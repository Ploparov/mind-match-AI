class MatcherService:
    _pc = None
    _index = None

    @classmethod
    def get_client(cls):
        if cls._pc is None:
            from pinecone import Pinecone
            from config import settings
            cls._pc = Pinecone(api_key=settings.pinecone_api_key)
        return cls._pc

    @classmethod
    def get_index(cls):
        if cls._index is None:
            from config import settings
            pc = cls.get_client()
            cls._index = pc.Index(settings.pinecone_index_name)
        return cls._index

    @classmethod
    def get_matches(cls, question_no: int, answer_text: str, category: str):
        # Prefix Padding Strategy for Thai text
        query_text = f"Perspective on {category}: {answer_text}"
        
        from config import settings
        pc = cls.get_client()
        index = cls.get_index()
        
        # Use Pinecone Inference API to embed and search in one go if possible, 
        # or embed first then search.
        embedding = pc.inference.embed(
            model="multilingual-e5-large",
            inputs=[query_text],
            parameters={"input_type": "query"}
        )
        
        results = index.query(
            vector=embedding[0].values,
            top_k=settings.pinecone_top_k,
            namespace=str(question_no),
            include_metadata=True
        )
        return results
