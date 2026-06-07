import google.generativeai as genai
from config.settings import Settings
from prompts.system_prompts import DRAFTING_PROMPT

class EmailDrafter:
    def __init__(self):
        # Initialize native Google SDK
        genai.configure(api_key=Settings.GEMINI_API_KEY)
        self.model = genai.GenerativeModel(
            model_name="gemini-1.5-flash",
            generation_config={"temperature": 0.7}
        )

    def write_email(self, name, company, context):
        try:
            formatted_prompt = DRAFTING_PROMPT.format(
                name=name, company=company, context=context
            )
            response = self.model.generate_content(formatted_prompt)
            return response.text
        except Exception as e:
            return f"Execution fault in Drafter: {type(e).__name__} - {str(e)}"