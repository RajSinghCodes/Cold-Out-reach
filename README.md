# 🚀 Cold Outreach Engine

An automated, AI-powered cold email outreach system. This engine reads prospect data from a Google Sheet, conducts live background research via Google Custom Search, synthesizes the context using Google's Gemini AI, and automatically stages personalized email drafts directly in your Gmail account.

## ✨ Features

* **Automated Lead Tracking:** Seamlessly integrates with Google Sheets to track who has been contacted. Skips previously processed rows to prevent duplicate emails.
* **Live Context Search:** Bypasses outdated models by scraping real-time news, blogs, and GitHub data for your prospect and their company using the Google Custom Search API.
* **Native AI Synthesis:** Uses Google's official `google-generativeai` SDK (Gemini 1.5 Flash) to parse search results and write highly personalized, natural-sounding cold emails.
* **Gmail Draft Staging:** Drops the final generated text directly into your Gmail "Drafts" folder for final human review before sending.

## 🛠️ Prerequisites

Before running the engine, you will need:
1. Python 3.8+ installed on your machine.
2. A Google Cloud Console project with the following APIs enabled:
   * Google Sheets API
   * Google Drive API
   * Custom Search API
   * Gmail API
3. A Google AI Studio API Key (for Gemini).
4. A Google Programmable Search Engine (CSE ID).

## ⚙️ Installation & Setup

**1. Clone the repository and navigate to the directory:**
```bash
git clone <your-repo-url>
cd cold-outreach-engine

2. Create and activate a virtual environment:

Bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
3. Install dependencies:

Bash
pip install -r requirements.txt
4. Configure Environment Variables:
Create a .env file inside the config/ directory and add your API keys:

Code snippet
GEMINI_API_KEY=your_google_ai_studio_key
GOOGLE_SEARCH_API_KEY=your_google_cloud_api_key
GOOGLE_CSE_ID=your_custom_search_engine_id
5. Authenticate Google Cloud:

Download your OAuth 2.0 Client ID JSON file from Google Cloud Console.

Rename it to credentials.json and place it in the root directory.

Note: Upon the first run, the script will open your browser twice to authenticate Sheets and Gmail separately. It will generate sheets_token.json and token.json automatically to prevent scope conflicts.

📂 Project Structure
Plaintext
cold-outreach-engine/
│
├── app.py                      # Main execution script
├── credentials.json            # Google Cloud OAuth credentials (User provided)
├── requirements.txt            # Python dependencies
│
├── config/
│   ├── .env                    # API keys (Do not commit to GitHub)
│   └── settings.py             # Environment variable validation
│
├── core/
│   ├── agent.py                # Handles Google Search & Gemini Context Extraction
│   └── drafter.py              # Handles the final Gemini email drafting
│
├── integrations/
│   ├── sheets_client.py        # Reads/Writes to the Google Tracker Sheet
│   └── gmail_client.py         # Stages drafts via the Gmail API
│
└── prompts/
    └── system_prompts.py       # Master prompt templates for the AI
🚀 Usage
Open your designated Outreach Tracker Google Sheet.

Ensure columns for Name and Company are filled out, and the Status column is completely blank for the rows you want to process.

Run the application:

Bash
python app.py
Check your terminal for execution logs, and navigate to your Gmail Drafts folder to review your generated emails!

