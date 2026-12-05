# 🎓 UniGuide AI — Intelligent University Assistant

**UniGuide AI** is a 24/7 Telegram virtual assistant designed to help university students—especially freshmen and international students—navigate campus logistics, administrative procedures, and student life[span_0](start_span)[span_0](end_span).

---

## ✨ Key Features

- **AI-Powered FAQ Assistant:** Answers student questions based on a structured `faq.json` knowledge base using an LLM API.
- **Smart Fallback & Department Routing:** When an exact answer is not in the database, the bot provides practical general guidance and directs the student to the appropriate Study Department (with building, room number, office hours, and email).
- **Direct Admin Feedback:** Built-in `/feedback` command and inline button allow students to send bug reports or suggestions straight to the administrator.
- **Automated Service Rating:** Tracks user query counts in SQLite and automatically prompts users with a 1–5 star inline rating keyboard on every 20th request.
- **Lightweight SQLite Analytics:** Stores user statistics (`users` table) and timestamped satisfaction ratings (`ratings` table).

---

## 🛠 Tech Stack

- **Language:** Python 3.10+
- **Telegram Framework:** `aiogram` 3.13+
- **Database:** SQLite (`aiosqlite`)
- **AI Integration:** OpenAI-compatible Async API (`openai`)

---

## 📁 Project Structure

```text
uniguide_bot/
├── .env                  # Secret tokens & configuration
├── .gitignore            # Git ignore rules
├── requirements.txt      # Project dependencies
├── main.py               # Application entry point
├── config/
│   └── settings.py       # Environment variable loader
├── data/
│   ├── faq.json          # University FAQs & Study Department contacts
│   └── uniguide.db       # SQLite database (auto-generated)
├── database/
│   ├── __init__.py
│   └── db.py             # Async SQLite queries
├── services/
│   ├── __init__.py
│   └── llm_service.py    # LLM prompt logic & JSON context injection
├── keyboards/
│   ├── __init__.py
│   └── inline.py         # Inline keyboards (ratings & feedback)
└── handlers/
    ├── __init__.py
    ├── start.py          # /start & /help handlers
    ├── feedback.py       # Feedback FSM & rating callbacks
    └── chat.py           # Main Q&A flow & 20-query milestone check
