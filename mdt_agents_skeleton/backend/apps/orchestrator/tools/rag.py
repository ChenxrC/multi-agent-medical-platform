
class RAG:
    def embed(self, text: str): return [0.0]
    def search(self, query: str, top_k: int = 5):
        return [{"id": f"ev{i}", "text": f"evidence {i}", "source":"CPG-demo","loc":"Sec 1."+str(i)} for i in range(top_k)]
