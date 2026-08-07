from google import genai

from app.core.settings import settings


class LLMService:
    """
    Handles communication with Google's Gemini models.
    """

    def __init__(self):
        self.client = genai.Client(
            api_key=settings.GOOGLE_API_KEY
        )

        self.model = "gemini-3.6-flash"

    def generate(self, prompt: str) -> str:
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
        )

        return response.text
