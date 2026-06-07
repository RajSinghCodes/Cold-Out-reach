import requests
import google.generativeai as genai
from config.settings import Settings
from prompts.system_prompts import RESEARCH_EXTRACTION_PROMPT

class GoogleResearchAgent:
    def __init__(self):
        self.api_key = Settings.GOOGLE_SEARCH_API_KEY
        self.cse_id = Settings.GOOGLE_CSE_ID
        
        # Initialize native Google SDK
        genai.configure(api_key=Settings.GEMINI_API_KEY)
        self.model = genai.GenerativeModel("gemini-1.5-flash")

    def get_context(self, name, company):
        query = f'"{name}" AND "{company}" (blog OR news OR launch OR github OR "ai")'
        
        try:
            # 1. Direct Search
            url = f"https://www.googleapis.com/customsearch/v1?key={self.api_key}&cx={self.cse_id}&q={query}"
            response = requests.get(url)
            response.raise_for_status()
            search_data = response.json()
            
            # 2. Extract snippets safely
            cleaned_data_strings = []
            for item in search_data.get('items', [])[:3]:
                title = item.get('title', 'No Title')
                snippet = item.get('snippet', 'No Snippet')
                cleaned_data_strings.append(f"Title: {title}\nSnippet: {snippet}")
            
            combined_search_text = "\n---\n".join(cleaned_data_strings)
            if not combined_search_text:
                combined_search_text = "No recent or relevant news found."
            
            # 3. Native Gemini Call (Bypassing LangChain)
            formatted_prompt = RESEARCH_EXTRACTION_PROMPT.format(
                name=name, company=company, data=combined_search_text
            )
            ai_response = self.model.generate_content(formatted_prompt)
            return ai_response.text
            
        except Exception as e:
            return f"Execution fault: {type(e).__name__} - {str(e)}"