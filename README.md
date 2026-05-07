# 🛰️ CareerSentry-AI: Autonomous Job Intelligence Agent

**CareerSentry-AI** is a sophisticated autonomous agent designed to revolutionize the internship hunt. It proactively monitors global job markets, analyzes role requirements using **Gemini 2.5-Flash**, and delivers high-signal matches directly to your device.

## 🚀 The Core Logic
Finding the right role is a data problem. **CareerSentry-AI** solves it through:
1.  **Deep-Web Hunting:** Uses the `JobSpy` engine to aggregate real-time data from LinkedIn, Indeed, and major Job Boards.
2.  **Neural Matching:** Employs LLM-based semantic analysis to compare complex job descriptions against a candidate's specific tech stack.
3.  **High-Signal Alerts:** Filters out noise and only alerts the user via Telegram when a "Match Score" of 70% or higher is achieved.
4.  **Autonomous Operations:** Scheduled as a background service to ensure you never miss a deadline.

## 🛠️ Tech Stack
- **AI Engine:** Google Gemini 2.5-Flash
- **Scraping Engine:** JobSpy (LinkedIn/Indeed/ZipRecruiter)
- **Messaging:** Telegram Bot API
- **Processing:** Python 3.x, Pandas, BeautifulSoup4
- **Automation:** Linux Cron / Background Daemon

## 📦 Deployment
1.  Clone the repo and install dependencies: `pip install -r requirements.txt`
2.  Configure `.env` with your API keys and Telegram ID.
3.  Execute `python sentinel.py` to start the engine.
4.  Run `./setup_sentinel.sh` to enable 24/7 autonomous monitoring.

---
*Built to bring intelligence and automation to the modern career search.*
