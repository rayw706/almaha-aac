import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.symbol_board import SymbolBoard
from src.sentence_generator import SentenceGenerator
from src.accessibility import AccessibilitySettings
from src.scenario_tester import ScenarioTester


class AlmahaAACScenarioTests(unittest.TestCase):
    def setUp(self) -> None:
        self.board = SymbolBoard()
        self.generator = SentenceGenerator()
        self.accessibility = AccessibilitySettings()
        self.tester = ScenarioTester()

    def test_symbol_selection_builds_message(self) -> None:
        self.board.toggle_symbol("food")
        self.board.toggle_symbol("water")
        self.assertEqual(self.board.get_selected_symbol_ids(), ["food", "water"])
        self.assertEqual(self.board.build_message(), "food water")

    def test_symbol_board_exposes_a_visual_grid(self) -> None:
        grid = self.board.get_symbol_grid()
        self.assertIn("needs", grid)
        self.assertEqual(grid["needs"][0].symbol_id, "food")
        self.assertEqual(grid["places"][0].symbol_id, "bathroom")

    def test_sentence_generation_is_bilingual(self) -> None:
        sentence_en = self.generator.generate_sentence(["food", "water"], language="en")
        sentence_ar = self.generator.generate_sentence(["food", "water"], language="ar")
        self.assertIn("want", sentence_en.lower())
        self.assertIn("أريد", sentence_ar)

    def test_accessibility_settings_support_rtl_ltr(self) -> None:
        self.assertEqual(self.accessibility.get_text_direction("en"), "ltr")
        self.assertEqual(self.accessibility.get_text_direction("ar"), "rtl")

    def test_scenario_tester_runs_five_scenarios(self) -> None:
        report = self.tester.run_scenarios()
        self.assertEqual(len(report["scenarios"]), 5)
        self.assertTrue(all(item["status"] in {"passed", "warning"} for item in report["scenarios"]))


if __name__ == "__main__":
    unittest.main()
