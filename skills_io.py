
import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY=os.getenv("API_KEY")
URL=os.getenv("BASE_URL")
MODEL=os.getenv("MODEL")

def ask_llm(prompt):
    response = requests.post(f"{URL}/chat/completions", headers={"Authorization": f"Bearer {API_KEY}"}, json={"model": MODEL, "messages": [{"role": "user", "content": prompt}]}, timeout=30)

    print(response.text)
    print(response.status_code)
    if response.status_code!=200:
        return None
    return response.json()["choices"][0]["message"]["content"]

print(ask_llm("Introduce yourself"))



