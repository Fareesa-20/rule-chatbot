# CodSoft Task 1: Rule-Based Chatbot

A rule-based conversational assistant built for **Task 1** of the **CodSoft Virtual Internship**. It matches user messages against structured patterns and rules to generate relevant responses, dynamic information (such as current time or date), jokes, motivational quotes, and CodSoft internship details.

**Live Deployed App:** `https://rule-chatbot-3sfatmwcfjhxr6r55cvzrm.streamlit.app/`

---

## Features

* **Intent & Pattern Matching (`bot_engine.py`)**: Evaluates user queries against defined patterns, normalizes common slang/text variations, returns matched replies along with intent metadata and confidence scores, and falls back gracefully when no rule matches.
* **Customizable Knowledge Base (`intents.json`)**: Stores intents, trigger patterns, and responses in clean JSON so you can add new topics without rewriting core logic.
* **CodSoft Internship Knowledge**: Answers questions about CodSoft, virtual internship structure/certificates, and Task 1.
* **Interactive UIs**:
  * **Streamlit App (`streamlit_app.py` + `.streamlit/config.toml`)**: Features quick-suggestion buttons, chat history via `st.session_state`, intent/confidence tags, and a warm cream, beige, and pastel violet theme.
  * **Flask Web App (`chatbot.py` + `templates/index.html`)**: Exposes `/` and `/chat` endpoints with a styled HTML/CSS/JS chat card.

---

## Project Structure

```text
rule-chatbot/
├── .streamlit/
│   └── config.toml         # Theme colors for Streamlit
├── templates/
│   └── index.html          # HTML/CSS/JS frontend for the Flask app
├── bot_engine.py           # Rule/intent matching and response engine
├── chatbot.py              # Flask application entry point
├── intents.json            # Intents, patterns, and responses
├── requirements.txt        # Python dependencies
├── streamlit_app.py        # Streamlit application entry point
├── .gitignore
└── README.md
```
## Setup & Installation

1. **Clone the repository**
   ```
   git clone <your-repository-url>
   cd rule-chatbot
   ```
2.  **Create and activate a virtual environment (recommended)**
   ```
   python -m venv .venv
   # Windows (PowerShell):
   .venv\Scripts\Activate.ps1
   # macOS / Linux:
   source .venv/bin/activate
```

3. **Install dependencies**
   ```
   pip install -r requirements.txt
   ```

   
