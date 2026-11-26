import os
import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY", "").strip()

if not api_key:
    raise ValueError("API key missing from .env")

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

payload = {
    "model": "openrouter/free",
    "messages": [
        {
            "role": "user",
            "content": "Say hello and confirm the API is working."
        }
    ]
}

response = requests.post(
    "https://openrouter.ai/api/v1/chat/completions",
    headers=headers,
    json=payload,
    timeout=60
)

print("HTTP Status:", response.status_code)

if response.status_code == 200:
    data = response.json()
    print("\nAI Response:")
    print(data["choices"][0]["message"]["content"])
else:
    print(response.text)