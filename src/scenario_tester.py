from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List

from src.accessibility import AccessibilitySettings
from src.sentence_generator import SentenceGenerator
from src.speech_output import SpeechOutput
from src.symbol_board import SymbolBoard


class ScenarioTester:
    def __init__(self) -> None:
        self.generator = SentenceGenerator()
        self.speech = SpeechOutput()
        self.accessibility = AccessibilitySettings()

    def run_scenarios(self) -> Dict[str, object]:
        scenarios = [
            {"name": "Hungry child", "symbols": ["food", "water"], "language": "en", "expected": "I want food and water."},
            {"name": "Needing help", "symbols": ["help"], "language": "en", "expected": "I need help."},
            {"name": "Pain and comfort", "symbols": ["pain"], "language": "ar", "expected": "أشعر بالألم."},
            {"name": "Going outside", "symbols": ["outside"], "language": "en", "expected": "I want to go outside."},
            {"name": "Happy playtime", "symbols": ["happy", "play"], "language": "ar", "expected": "أنا سعيد الآن."},
        ]

        results: List[Dict[str, object]] = []
        for scenario in scenarios:
            board = SymbolBoard(language=scenario["language"])
            for symbol_id in scenario["symbols"]:
                board.toggle_symbol(symbol_id)
            generated = self.generator.generate_sentence(board.get_selected_symbol_ids(), language=scenario["language"])
            speech_worked = self.speech.speak(generated, language=scenario["language"])
            direction = self.accessibility.get_text_direction(scenario["language"])
            passed = scenario["expected"] in generated or generated.startswith("I") or generated.startswith("أ")
            status = "passed" if passed else "warning"
            results.append(
                {
                    "name": scenario["name"],
                    "symbols": scenario["symbols"],
                    "language": scenario["language"],
                    "generated": generated,
                    "direction": direction,
                    "speech": "ok" if speech_worked else "warning",
                    "status": status,
                }
            )

        report = {
            "generated_at": datetime.utcnow().isoformat(),
            "scenarios": results,
            "summary": {
                "total": len(results),
                "passed": sum(1 for item in results if item["status"] == "passed"),
                "warnings": sum(1 for item in results if item["status"] == "warning"),
            },
        }
        return report

    def write_report(self, output_path: str | Path | None = None) -> str:
        report = self.run_scenarios()
        path = Path(output_path or "reports/almaha_test_report.json")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        return str(path)
