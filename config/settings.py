import os
from dotenv import load_dotenv

# Force reload the environment variables
load_dotenv(override=True)

# --- THE GHOST KILLER ---
# If Windows cached the old key, delete it from memory so LangChain can't see it
if "GOOGLE_API_KEY" in os.environ:
    del os.environ["GOOGLE_API_KEY"]
# ------------------------

class Settings:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    GOOGLE_SEARCH_API_KEY = os.getenv("GOOGLE_SEARCH_API_KEY") 
    GOOGLE_CSE_ID = os.getenv("GOOGLE_CSE_ID")

    @classmethod
    def validate(cls):
        missing = []
        if not cls.GEMINI_API_KEY: missing.append("GEMINI_API_KEY")
        if not cls.GOOGLE_SEARCH_API_KEY: missing.append("GOOGLE_SEARCH_API_KEY") 
        if not cls.GOOGLE_CSE_ID: missing.append("GOOGLE_CSE_ID")
        
        if missing:
            raise ValueError(f"Missing required environment variables: {', '.join(missing)}")

Settings.validate()