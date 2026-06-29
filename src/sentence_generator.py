from __future__ import annotations

import os
from typing import List, Optional


class SentenceGenerator:
    def __init__(self, model_name: Optional[str] = None) -> None:
        self.model_name = model_name or os.getenv("ALMAHA_MODEL_NAME", "google/mt5-small")
        self.pipeline = None
        self.last_error: Optional[str] = None
        self._load_pipeline()

    def _load_pipeline(self) -> None:
        try:
            from transformers import pipeline
        except Exception as exc:  # pragma: no cover - dependency may be missing
            self.last_error = str(exc)
            return

        try:
            self.pipeline = pipeline("text2text-generation", model=self.model_name, tokenizer=self.model_name)
        except Exception as exc:  # pragma: no cover - model download may fail
            self.last_error = str(exc)
            self.pipeline = None

    def _rule_based_sentence(self, symbol_ids: List[str], language: str) -> str:
        joined = " ".join(symbol_ids)
        if language == "ar":
            if "food" in symbol_ids or "water" in symbol_ids:
                return "أريد طعامًا وماءً."
            if "help" in symbol_ids:
                return "أحتاج إلى المساعدة."
            if "pain" in symbol_ids:
                return "أشعر بالألم."
            if "happy" in symbol_ids:
                return "أنا سعيد الآن."
            if "outside" in symbol_ids:
                return "أريد الذهاب خارجًا."
            return f"أريد {joined}."

        if "food" in symbol_ids or "water" in symbol_ids:
            return "I want food and water."
        if "help" in symbol_ids:
            return "I need help."
        if "pain" in symbol_ids:
            return "I am in pain."
        if "happy" in symbol_ids:
            return "I am happy now."
        if "outside" in symbol_ids:
            return "I want to go outside."
        return f"I want {joined}."

    def generate_sentence(self, symbol_ids: List[str], language: str = "en") -> str:
        if not symbol_ids:
            return "I need help." if language != "ar" else "أحتاج إلى المساعدة."

        if self.pipeline is not None:
            prompt = f"Convert AAC symbols into a natural {language} sentence: {' '.join(symbol_ids)}"
            try:
                result = self.pipeline(prompt, max_length=40, do_sample=False)[0]["generated_text"]
                if result and len(result.strip()) > 3:
                    return result.strip()
            except Exception as exc:  # pragma: no cover - runtime model failure
                self.last_error = str(exc)

        return self._rule_based_sentence(symbol_ids, language)
