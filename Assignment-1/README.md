# AccuKnox Python & Database Assessment — Practice Project

Implements all three coding tasks from Assignment 1:
1. REST API books retrieval → SQLite storage → display.
2. Student score API retrieval → average calculation → bar chart.
3. CSV user import → SQLite storage.

## Setup
See `HOW_TO_RUN_WINDOWS.md` for PowerShell commands, or install dependencies with:
`pip install -r requirements.txt`

## Assumptions
See `ASSUMPTIONS_AND_LIMITATIONS.md`. In particular, the prompt did not specify a books API, so Open Library is used. It also did not provide a student API, so a local FastAPI sample endpoint is included.

## Verification
Run `python -m unittest discover -s tests -v`. Tests mock the external API and verify SQLite inserts, duplicate handling, score averages, chart creation, and CSV validation.

**Submission integrity:** The employer says copied AI answers may lead to rejection. Review and understand every line, run the project yourself, make your own improvements, and only submit work you can explain. This scaffold does not guarantee selection.
