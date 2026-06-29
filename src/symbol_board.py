from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List


@dataclass(frozen=True)
class Symbol:
    symbol_id: str
    label_en: str
    label_ar: str
    category: str
    icon: str = "◉"


class SymbolBoard:
    def __init__(self, language: str = "en") -> None:
        self.language = language
        self.selected_symbol_ids: List[str] = []
        self.symbols: Dict[str, Symbol] = {
            "food": Symbol("food", "food", "طعام", "needs", "🍽️"),
            "water": Symbol("water", "water", "ماء", "needs", "💧"),
            "help": Symbol("help", "help", "مساعدة", "needs", "🆘"),
            "pain": Symbol("pain", "pain", "ألم", "emotions", "🤕"),
            "happy": Symbol("happy", "happy", "سعيد", "emotions", "😊"),
            "sad": Symbol("sad", "sad", "حزين", "emotions", "😢"),
            "play": Symbol("play", "play", "يلعب", "activities", "🧸"),
            "bathroom": Symbol("bathroom", "bathroom", "حمام", "places", "🚽"),
            "outside": Symbol("outside", "outside", "خارج", "places", "🌳"),
            "home": Symbol("home", "home", "بيت", "places", "🏠"),
            "sleep": Symbol("sleep", "sleep", "ينام", "activities", "😴"),
            "want": Symbol("want", "want", "أريد", "needs", "🙏"),
        }
        self.categories = [
            ("needs", "Needs"),
            ("emotions", "Emotions"),
            ("activities", "Activities"),
            ("places", "Places"),
        ]

    def toggle_symbol(self, symbol_id: str) -> None:
        if symbol_id in self.selected_symbol_ids:
            self.selected_symbol_ids.remove(symbol_id)
        else:
            self.selected_symbol_ids.append(symbol_id)

    def get_selected_symbol_ids(self) -> List[str]:
        return list(self.selected_symbol_ids)

    def get_symbols_for_category(self, category: str) -> List[Symbol]:
        return [symbol for symbol in self.symbols.values() if symbol.category == category]

    def get_symbol_grid(self) -> Dict[str, List[Symbol]]:
        grid: Dict[str, List[Symbol]] = {}
        for category_key, _ in self.categories:
            grid[category_key] = self.get_symbols_for_category(category_key)
        return grid

    def build_message(self) -> str:
        labels = [self.symbols[sid].label_en for sid in self.selected_symbol_ids]
        return " ".join(labels)

    def build_message_localized(self, language: str | None = None) -> str:
        current_language = language or self.language
        labels = [self.symbols[sid].label_ar if current_language == "ar" else self.symbols[sid].label_en for sid in self.selected_symbol_ids]
        return " ".join(labels)

    def clear_selection(self) -> None:
        self.selected_symbol_ids.clear()
