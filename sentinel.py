import os
import requests
import logging
from dotenv import load_dotenv
import google.generativeai as genai
from jobspy import scrape_jobs
import pandas as pd

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

# --- YOUR SKILLS ---
USER_SKILLS = """
- Languages: Python, JavaScript, SQL
- Frameworks: FastAPI, Express, React
- Expertise: AI Automation, Web Scraping, Linux
"""
# --------------------

def fetch_jobs():
    """Uses JobSpy to find the latest job postings."""
    logger.info("Fetching jobs from LinkedIn and Indeed...")
    try:
        jobs = scrape_jobs(
            site_name=["linkedin", "indeed"],
            search_term="Python Intern",
            location="Remote",
            results_wanted=5,
            hours_old=72, # Last 3 days
            country_indeed='india'
        )
        
        # Convert to list of dicts for easier processing
        return jobs.to_dict('records')
    except Exception as e:
        logger.error(f"JobSpy error: {e}")
        return []

def analyze_job(job):
    """Uses Gemini to analyze the job."""
    title = job.get('title', 'Unknown')
    desc = job.get('description', '')
    url = job.get('job_url', '')
    
    if not desc or len(desc) < 200: return
    
    logger.info(f"Analyzing: {title}")
    
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel('models/gemini-2.5-flash-lite')
    
    prompt = f"""
    Compare this job with my skills: {USER_SKILLS}.
    JOB: {title}
    DESCRIPTION: {desc[:3000]}
    
    Format:
    MATCH: [0-100]%
    INSIGHT: [1 sentence on why this is good/bad]
    """
    
    try:
        response = model.generate_content(prompt)
        text = response.text
        
        # Extract score
        score = 0
        if "MATCH:" in text:
            score_str = text.split("MATCH:")[1].split("%")[0].strip()
            score = int(''.join(filter(str.isdigit, score_str)))
            
        if score >= 70:
            send_telegram_alert(title, text, url)
    except Exception as e:
        logger.error(f"AI error: {e}")

def send_telegram_alert(title, analysis, url):
    """Sends high-match alert."""
    logger.info(f"🔥 Found Match for {title}!")
    msg = f"🔥 <b>Job Match: {title}</b>\n\n"
    msg += f"{analysis}\n"
    msg += f"<b>Link:</b> {url}"
    
    requests.post(f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage", json={
        "chat_id": TELEGRAM_CHAT_ID, "text": msg, "parse_mode": "HTML"
    })

def main():
    logger.info("Career Sentinel starting...")
    jobs = fetch_jobs()
    logger.info(f"Fetched {len(jobs)} jobs. Analyzing...")
    for job in jobs:
        analyze_job(job)

if __name__ == "__main__":
    main()
