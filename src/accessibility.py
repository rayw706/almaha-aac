from __future__ import annotations

from typing import Dict


class AccessibilitySettings:
    def __init__(self) -> None:
        self.font_scale = 1.2
        self.high_contrast = True

    def get_text_direction(self, language: str) -> str:
        return "rtl" if language == "ar" else "ltr"

    def get_padding(self) -> int:
        return 16

    def get_button_size(self) -> tuple[int, int]:
        return (140, 70)

    def get_theme(self) -> Dict[str, str]:
        return {
            "background": "#0F172A",
            "foreground": "#F8FAFC",
            "accent": "#38BDF8",
            "secondary": "#22C55E",
        }
