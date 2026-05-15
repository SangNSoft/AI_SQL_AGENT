from google import genai

class GeminiClient:
    def __init__(self, api_key: str):
        self.client = genai.Client(api_key=api_key)

    def ask(self, question: str) -> str:
        response = self.client.models.generate_content(
            model="models/gemini-2.5-flash",
            contents=question
        )
        return response.text