# Customer Policy Agent

An AI agent for a made-up Malaysian online shop. It answers policy questions in English or Malay, checks orders and saves questions it cannot answer as support tickets.

## Features
- Policy search (TF-IDF) with the source section named
- Order lookup from SQLite through a read-only connection
- 14-day refund window check
- Support tickets for questions the policies do not cover
- Streamlit chat screen

## Tech
Python, Gemini API (function calling), scikit-learn, SQLite, Streamlit

## Files
- `app.py`: chat screen
- `agent.py`: rules and model connection
- `tools.py`: functions the agent can call
- `db.py`: database
- `policies/`: shop policies
- `test_questions.csv`: test questions and results

## Run it
1. Install Python 3.10 or newer.
2. `pip install -r requirements.txt`
3. Get an API key at https://aistudio.google.com/apikey
4. Set it in your terminal:
   - Command Prompt: `set GEMINI_API_KEY=your-key`
   - PowerShell: `$env:GEMINI_API_KEY="your-key"`
   - Mac/Linux: `export GEMINI_API_KEY="your-key"`
5. `streamlit run app.py`

## Testing
30 manual test questions written for this demo: 28 passed on the first try.

The 2 failures were promises the agent could not keep:
- It said a human would reply after saving a ticket.
- It offered to help with a warranty claim, which it cannot submit.

Both passed after I changed the agent's rules. The full set was not rerun after those changes.

## Limits
- All policies and orders are made up.
- No login, so anyone can look up any order ID.
- Tickets are saved, but nobody is notified.
- Orders have no expected delivery date, so lateness cannot be checked.
- Free-tier chats may be used by Google, so do not enter real personal data.

## Credit
Built with AI assistance (Claude) for the starter code and guidance. I set it up, ran it and tested it.
