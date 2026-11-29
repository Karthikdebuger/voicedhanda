# VoiceDhanda

**Voice-first AI business tool for Indian street food vendors.**

Built for the **Scaler × Wispr Flow "India Runs on Voice" Hackathon** (Small Business Track).

---

## What It Does

- **Voice Billing with Confirm-Before-Save:** Speak *"5 chai aur 3 samosa becha"* — VoiceDhanda shows an itemized receipt with totals computed deterministically in code (never by an LLM) and waits for one-tap confirmation so street noise never corrupts your ledger.
- **Voice Expense & Price-Alert Tracking:** Speak *"2 litre doodh 60 rupye kharida"* — logs the purchase and automatically flags ingredient price hikes (e.g., Milk ₹55 → ₹60, +9.1%).
- **Daily Profit Verdict:** Compares today's sales minus expenses against the vendor's personal daily target.
- **AI + Weather + Festival Advice:** Combines your 14-day sales history, upcoming Indian festivals, and local weather to tell you what to stock tomorrow — and reads it aloud.
- **Zero-Key Graceful Degradation:** Starts immediately on port `3000` without any `.env` or secret API keys using built-in Web Speech API, keyword fallback parsing, and rule-based insights.

---

## Quick Start with Docker (Recommended)

```bash
git clone https://github.com/Karthikdebuger/voicedhanda.git
cd voicedhanda
docker compose up
```

Open **[http://localhost:3000](http://localhost:3000)** in your browser. No `.env` file or secret API keys required!

---

## Quick Start Locally (Python)

```bash
pip install -r requirements.txt
python app/main.py
```

Open **[http://localhost:3000](http://localhost:3000)**.

---

## Optional API Keys

Copy `.env.example` to `.env` to enable enhanced cloud AI features:

| Key | Purpose | Fallback When Missing |
|---|---|---|
| `GEMINI_API_KEY` | Smarter multilingual NLU & conversational advice | Keyword/regex parser + rule-based Hinglish advisor |
| `OPENWEATHER_API_KEY` | Live weather-aware stock advice | Offline weather defaults + clear status indicator |
| `SARVAM_API_KEY` | Enhanced Indian language STT/TTS | Browser Web Speech API (`SpeechRecognition` & `speechSynthesis`) |
| `WISPR_API_KEY` | Wispr Flow streaming voice recognition | Browser Web Speech API + typed command fallback |

---

## Tech Stack

- **Backend:** FastAPI (Python 3.11), Uvicorn, Pydantic
- **Database:** SQLite via `aiosqlite` (seeded with 14 days of realistic demo data for *Raju Tea Stall*)
- **Frontend:** Mobile-first Vanilla HTML5, CSS3, JavaScript (Web Speech API, IndexedDB offline support)
- **AI / External:** Google Gemini (`google-genai`), OpenWeatherMap (`httpx`)
- **Container:** Docker & Docker Compose

---

## API Endpoints

- `GET /api/health` — API key & service availability status
- `GET / POST /api/setup` — Get or update vendor profile & daily target
- `POST /api/parse` — Parse voice transcript into `bill`, `expense`, or `query`
- `POST /api/bill` — Save bill (with deterministic code-computed `grand_total`)
- `POST /api/bill/{id}/confirm` — Confirm a pending bill
- `GET /api/bills/today` — Today's confirmed bills
- `POST /api/expense` — Save expense and check ingredient price changes
- `GET /api/expenses/today` — Today's expenses
- `GET /api/summary/today` — Today's sales, expenses, profit, and target verdict
- `GET /api/summary/weekly` — 7-day breakdown
- `GET /api/summary/top-items` — Top-selling menu items
- `GET /api/prices` — Recent ingredient price alerts
- `GET /api/festivals` — Upcoming Indian festivals
- `GET /api/advice` — Actionable business advice
- `GET / POST /api/menu` — View or add menu items

---

## Team

- Built during the Scaler × Wispr Flow "India Runs on Voice" Hackathon (Nov 2026).
