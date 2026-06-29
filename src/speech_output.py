from __future__ import annotations

from typing import Optional


class SpeechOutput:
    def __init__(self) -> None:
        self.engine = None
        self.last_error: Optional[str] = None
        self._initialize_engine()

    def _initialize_engine(self) -> None:
        try:
            import pyttsx3
        except Exception as exc:  # pragma: no cover - dependency may be missing
            self.last_error = str(exc)
            return

        try:
            self.engine = pyttsx3.init()
        except Exception as exc:  # pragma: no cover - engine startup may fail
            self.last_error = str(exc)
            self.engine = None

    def speak(self, text: str, language: str = "en") -> bool:
        if not text:
            return False
        if self.engine is None:
            return False

        try:
            self.engine.setProperty("rate", 150)
            if language == "ar":
                self.engine.setProperty("voice", self._preferred_voice())
            self.engine.say(text)
            self.engine.runAndWait()
            return True
        except Exception as exc:  # pragma: no cover - runtime speech failure
            self.last_error = str(exc)
            return False

    def _preferred_voice(self) -> str:
        voices = self.engine.getProperty("voices") if self.engine else []
        for voice in voices:
            name = getattr(voice, "id", "")
            if "arabic" in name.lower() or "ar" in name.lower():
                return name
        return voices[0].id if voices else ""
