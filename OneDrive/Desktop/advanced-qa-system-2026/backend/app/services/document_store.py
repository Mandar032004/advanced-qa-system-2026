class DocumentStore:
    def __init__(self):
        self.documents = {}
        print("📦 DocumentStore initialized")

    def add_document(self, doc_id: str, text: str):
        print(f"✅ Storing document: {doc_id}")
        self.documents[doc_id] = text

    def get_document(self, doc_id: str):
        print(f"🔍 Looking for document: {doc_id}")
        return self.documents.get(doc_id)
