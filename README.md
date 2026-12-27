# Customer Policy Agent
An AI agent that answers shop policy questions with sources, checks orders and hands unknown cases to a human.
All policies and orders are made up.

## Run it
1. Install Python 3.10 or newer.
2. `pip install -r requirements.txt`
3. Get a free API key at https://aistudio.google.com/apikey
4. Set it in your terminal:
   - Windows PowerShell: `$env:GEMINI_API_KEY="your-key"`
   - Mac/Linux: `export GEMINI_API_KEY="your-key"`
5. `streamlit run app.py`

If you hit a quota error, set `GEMINI_MODEL` to `gemini-3.5-flash-lite` the same way and restart.
Free-tier chats may be used by Google to improve its products, so do not type real personal data.

## How it works
Policy sections are searched with TF-IDF. The model decides which tool to call.

## Next steps
- Grow test_questions.csv to 30, run them and record the score here.
- Compare TF-IDF search with embeddings (e.g. ChromaDB).
