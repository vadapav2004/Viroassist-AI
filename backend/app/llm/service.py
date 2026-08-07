from google import genai
from app.core.settings import settings


class LLMService:
    def __init__(self):
        self.client = genai.Client(api_key=settings.GOOGLE_API_KEY)

        # Use the exact model name returned by list()
        self.model = "models/gemini-flash-latest"

    def generate(self, prompt: str) -> str:
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
        )
        return response.text
