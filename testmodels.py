from google import genai

client = genai.Client(api_key="AIzaSyBf2v9vQCwNI-VKauFJ7XfgQWnPTJVlr20")

models = client.models.list()

for m in models:
    print(m.name)