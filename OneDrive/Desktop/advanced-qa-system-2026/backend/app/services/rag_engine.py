import numpy as np
import torch
from sentence_transformers import SentenceTransformer, util
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM


class RAGEngine:
    def __init__(self):
        # Embeddings
        self.embedder = SentenceTransformer("all-MiniLM-L6-v2")

        # Generative LLM (CPU-friendly)
        self.tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-base")
        self.llm = AutoModelForSeq2SeqLM.from_pretrained("google/flan-t5-base")

    def chunk_text(self, text, max_words=120):
        """
        Chunk text by paragraphs first, then by size.
        Preserves semantic structure (titles, author lines, etc.)
        """
        paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
        chunks = []

        for para in paragraphs:
            words = para.split()
            if len(words) <= max_words:
                chunks.append(para)
            else:
                for i in range(0, len(words), max_words):
                    chunks.append(" ".join(words[i:i + max_words]))

        return chunks

    def retrieve(self, chunks, question, top_k=5):
        chunk_embeddings = self.embedder.encode(
            chunks, convert_to_tensor=True, normalize_embeddings=True
        )
        question_embedding = self.embedder.encode(
            question, convert_to_tensor=True, normalize_embeddings=True
        )

        scores = util.cos_sim(question_embedding, chunk_embeddings)[0]
        top_indices = torch.topk(scores, k=min(top_k, len(chunks))).indices

        return [chunks[i] for i in top_indices]

    def generate_answer(self, context, question):
        prompt = (
            "Answer the question using ONLY the information in the context.\n"
            "If the answer is not present, say exactly: Not found in document.\n\n"
            f"Context:\n{context}\n\n"
            f"Question:\n{question}"
        )

        inputs = self.tokenizer(
            prompt, return_tensors="pt", truncation=True, max_length=512
        )
        outputs = self.llm.generate(
            **inputs,
            max_new_tokens=128,
            do_sample=False
        )

        return self.tokenizer.decode(outputs[0], skip_special_tokens=True)

    def answer(self, document: str, question: str):
        chunks = self.chunk_text(document)

        if not chunks:
            return {"answer": "Document is empty", "confidence": 0.0}

        relevant_chunks = self.retrieve(chunks, question)
        context = "\n".join(relevant_chunks)

        answer = self.generate_answer(context, question)

        return {
            "answer": answer,
            "confidence": 0.9
        }
