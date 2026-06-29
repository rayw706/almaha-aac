# Al Maha AAC

Al Maha (المها) is a bilingual Arabic-English AAC application for non-verbal children with autism in Saudi Arabia. The app lets children select visual symbols, combine them into a message, and hear a natural sentence in Arabic or English.

## Features
- Large, accessible symbol buttons with high-contrast visuals
- Bilingual support for Arabic and English
- RTL and LTR layout support for the target audience
- Sentence generation using a Hugging Face text-to-text model when available, with a deterministic fallback for offline or low-resource environments
- Text-to-speech output for spoken messages
- Scenario-based testing and reporting

## Project structure
- src/symbol_board.py — symbol grid and selection logic
- src/sentence_generator.py — symbol-to-sentence generation
- src/speech_output.py — speech synthesis
- src/accessibility.py — RTL/LTR and accessibility helpers
- src/scenario_tester.py — scenario-based testing and reporting
- main.py — application entry point

## Run locally
1. Install dependencies:
   pip install -r requirements.txt
2. Start the CLI demo:
   python main.py
3. To generate a test report:
   python - <<'PY'
from src.scenario_tester import ScenarioTester
print(ScenarioTester().write_report())
PY

## Testing
Run the scenario tests with:

python -m unittest discover -s tests -v
