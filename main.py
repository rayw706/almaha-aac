from __future__ import annotations

import os
from typing import Optional

from src.accessibility import AccessibilitySettings
from src.sentence_generator import SentenceGenerator
from src.speech_output import SpeechOutput
from src.symbol_board import SymbolBoard


class AlMahaApp:
    def __init__(self) -> None:
        self.board = SymbolBoard(language="en")
        self.generator = SentenceGenerator()
        self.speech = SpeechOutput()
        self.accessibility = AccessibilitySettings()
        self.language = "en"

    def set_language(self, language: str) -> None:
        self.language = language
        self.board.language = language

    def build_message(self) -> str:
        return self.board.build_message_localized(self.language)

    def generate_sentence(self) -> str:
        return self.generator.generate_sentence(self.board.get_selected_symbol_ids(), language=self.language)

    def speak(self, text: Optional[str] = None) -> bool:
        return self.speech.speak(text or self.generate_sentence(), language=self.language)

    def run_cli(self) -> None:
        print("Al Maha AAC")
        print("Accessible communication board")
        print("Available symbols:")
        for category_key, category_title in self.board.categories:
            symbols = ", ".join(f"{symbol.symbol_id}" for symbol in self.board.get_symbol_grid()[category_key])
            print(f"- {category_title}: {symbols}")
        while True:
            print("Current message:", self.build_message())
            user_input = input("Enter symbol ids, or 'quit': ").strip().lower()
            if user_input in {"q", "quit"}:
                break
            if user_input:
                for token in user_input.split():
                    if token in self.board.symbols:
                        self.board.toggle_symbol(token)
                sentence = self.generate_sentence()
                print("Sentence:", sentence)
                self.speak(sentence)

    def run_gui(self) -> None:
        try:
            import tkinter as tk
        except Exception as exc:  # pragma: no cover - GUI may not be available
            print(f"GUI unavailable: {exc}")
            self.run_cli()
            return

        root = tk.Tk()
        root.title("Al Maha AAC")
        root.geometry("900x700")
        theme = self.accessibility.get_theme()
        root.configure(bg=theme["background"])

        title = tk.Label(root, text="Al Maha AAC", fg=theme["foreground"], bg=theme["background"], font=("Arial", 24, "bold"))
        title.pack(pady=10)

        direction = self.accessibility.get_text_direction(self.language)
        status_text = tk.StringVar(value="Select symbols to build a message")
        selected_text = tk.StringVar(value=self.build_message())
        sentence_text = tk.StringVar(value="")

        def refresh_display() -> None:
            selected_text.set(self.build_message())
            sentence_text.set(self.generate_sentence())
            status_text.set("Selected symbols")

        def toggle_symbol(symbol_id: str) -> None:
            self.board.toggle_symbol(symbol_id)
            refresh_display()

        def switch_language() -> None:
            self.set_language("ar" if self.language == "en" else "en")
            refresh_display()
            root.configure(bg=theme["background"])

        language_button = tk.Button(root, text="العربية / English", command=switch_language, bg=theme["accent"], fg=theme["foreground"], font=("Arial", 14), height=2, width=20)
        language_button.pack(pady=6)

        selection_frame = tk.Frame(root, bg=theme["background"])
        selection_frame.pack(pady=8)
        tk.Label(selection_frame, textvariable=selected_text, fg=theme["foreground"], bg=theme["background"], font=("Arial", 16), wraplength=700, justify="center").pack()

        sentence_frame = tk.LabelFrame(root, text="Generated sentence", bg=theme["background"], fg=theme["foreground"], padx=10, pady=10)
        sentence_frame.pack(fill="x", padx=20, pady=10)
        tk.Label(sentence_frame, textvariable=sentence_text, fg=theme["foreground"], bg=theme["background"], font=("Arial", 16), wraplength=800, justify="center").pack()

        buttons_frame = tk.Frame(root, bg=theme["background"])
        buttons_frame.pack(padx=20, pady=10)

        for category, title in self.board.categories:
            category_frame = tk.LabelFrame(buttons_frame, text=title, bg=theme["background"], fg=theme["foreground"], padx=8, pady=8)
            category_frame.pack(side="left", padx=8, anchor="n")
            for symbol in self.board.get_symbols_for_category(category):
                button = tk.Button(
                    category_frame,
                    text=f"{symbol.icon} {symbol.label_en if self.language == 'en' else symbol.label_ar}",
                    command=lambda sid=symbol.symbol_id: toggle_symbol(sid),
                    bg=theme["accent"],
                    fg=theme["foreground"],
                    font=("Arial", 14),
                    width=16,
                    height=2,
                )
                button.pack(fill="x", padx=4, pady=4)

        speak_button = tk.Button(root, text="Speak", command=lambda: self.speak(sentence_text.get()), bg=theme["secondary"], fg=theme["foreground"], font=("Arial", 16), height=2, width=18)
        speak_button.pack(pady=12)

        if direction == "rtl":
            root.tk.call("tk", "scaling", 1.2)

        refresh_display()
        root.mainloop()


if __name__ == "__main__":
    app = AlMahaApp()
    if os.environ.get("DISPLAY"):
        app.run_gui()
    else:
        app.run_cli()
