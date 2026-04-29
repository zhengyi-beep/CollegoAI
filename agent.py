
from langchain.vectorstores import FAISS
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.llms import OpenAI

class CampusAgent:
    def __init__(self):
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        self.db = FAISS.load_local("kb", self.embeddings)
        self.llm = OpenAI(temperature=0)

    def ask(self, query):
        docs = self.db.similarity_search(query, k=3)
        context = "\n".join([d.page_content for d in docs])
        prompt = f"基于以下信息回答:\n{context}\n问题:{query}"
        return self.llm(prompt)
