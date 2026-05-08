import requests
import os

api_key = os.getenv("GEMINI_API_KEY")
response = requests.get(f"https://generativelanguage.googleapis.com/v1/models?key={api_key}")

# This prints a list of all currently valid model strings!
print([model['name'] for model in response.json().get('models', [])])