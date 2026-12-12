# CHEMREPORT AI — Premium Desktop Dashboard

## Run locally
Install Python 3.10+ and run:
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Gemini setup
Set `GEMINI_API_KEY` as an environment variable, or add it to Streamlit secrets:
```toml
GEMINI_API_KEY = "YOUR_API_KEY"
```
Never commit API keys to GitHub.

## Deploy online
1. Upload this folder to a GitHub repository.
2. Visit https://share.streamlit.io/
3. Deploy `app.py`.
4. Add `GEMINI_API_KEY` in app Secrets if you want AI features.

## Modules
- Overview dashboard with animated architecture and module cards
- PubChem compound search and molecular descriptors
- Elemental formula parsing and interactive chart
- 3D molecular viewer with nitrogen/sulfur highlighting when a PubChem 3D conformer exists
- Gemini chemistry assistant (optional API key)
- Compound comparison
- Session-based virtual lab notebook
- Evidence and safety center
- JSON and PDF report export

## Honest limitations
This is a working academic prototype, not a validated chemical analysis instrument. Formula-derived element counts are not experimental tests. The safety page intentionally does not invent GHS classifications; authoritative SDS/GHS integration is a future task. Notebook data is session-based and will not persist after the session ends. Functional group SMARTS analysis, DOCX export, user accounts, database persistence, and validated benchmark testing remain future enhancements.
