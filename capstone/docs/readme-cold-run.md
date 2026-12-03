# README-Only Cold Run

**Date:** December 3, 2026
**Platform:** macOS

## Fresh-clone environment

- Source: `https://github.com/anikaraoo18/TICKER-research.git`
- Commit: `dd757572c0f5c3e14fe2885d7a2496d60221c830` on `main`
- A new isolated virtual environment was created.
- Dependencies installed successfully from `capstone/requirements.txt`.
- `GENAI_API_KEY` and `GENAI_MODEL` were explicitly unavailable.

## README commands and result

- App command: `streamlit run capstone/app.py`
- Streamlit launched successfully. It selected `http://localhost:8503` because
  other local ports were occupied; the fresh-clone dashboard was opened and
  visibly confirmed.
- The AI Challenger was not clicked. No API key and no AI call were used.
- Test command: `python -B -m unittest discover -s capstone/tests -v`
- Test result: 20 tests passed.
- First error text: None for the successful manual cold run.

This record documents a successful fresh-clone verification using the README
workflow. It does not authorize a trade or change any capstone decision.
