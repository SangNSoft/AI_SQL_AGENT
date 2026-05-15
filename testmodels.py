from google import genai
import os
from dotenv import load_dotenv
load_dotenv()
# AI
apikey =os.getenv("GEMINI_API_KEY")


client = genai.Client(api_key=apikey)

models = client.models.list()

for m in models:
    print(m.name)