import torch
from transformers import AutoTokenizer, AutoModelForQuestionAnswering

from app.config import MODEL_NAME, DEVICE
from app.services.chunker import chunk_text
from app.services.preprocessing import clean_text


class QuestionAnsweringEngine:
    def __init__(self):
        self.tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
        self.model = AutoModelForQuestionAnswering.from_pretrained(MODEL_NAME)
        self.model.to(DEVICE)
        self.model.eval()

    def answer(self, context: str, question: str):
        context = clean_text(context)

        chunks = chunk_text(context, self.tokenizer)

        best_answer = ""
        best_score = None  # ✅ IMPORTANT CHANGE

        for chunk in chunks:
            inputs = {
                "input_ids": torch.tensor([chunk["input_ids"]]).to(DEVICE),
                "attention_mask": torch.tensor([chunk["attention_mask"]]).to(DEVICE),
            }

            with torch.no_grad():
                outputs = self.model(**inputs)

            start_scores = outputs.start_logits
            end_scores = outputs.end_logits

            start_index = torch.argmax(start_scores).item()
            end_index = torch.argmax(end_scores).item()

            # ✅ SAFETY CHECK
            if end_index < start_index:
                continue

            score = (
                start_scores[0][start_index]
                + end_scores[0][end_index]
            ).item()

            answer = self.tokenizer.decode(
                chunk["input_ids"][start_index : end_index + 1],
                skip_special_tokens=True,
            )

            if answer.strip() and (best_score is None or score > best_score):
                best_score = score
                best_answer = answer

        # ✅ FINAL SAFE RESPONSE
        if best_answer.strip() == "":
            return {
                "answer": "No clear answer found in the document.",
                "confidence": 0.0,
            }

        return {
            "answer": best_answer,
            "confidence": float(best_score),
        }
