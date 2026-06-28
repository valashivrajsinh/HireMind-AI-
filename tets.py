import os
import requests
from pathlib import Path
from dotenv import load_dotenv

# -----------------------------
# Load .env
# -----------------------------
env_path = Path(__file__).parent / ".env"

print("=" * 60)
print("Loading .env from:")
print(env_path)

loaded = load_dotenv(env_path)

print("Loaded:", loaded)
print("=" * 60)

# -----------------------------
# Read Token
# -----------------------------
token = (
    os.getenv("HUGGINGFACEHUB_API_TOKEN")
    or os.getenv("HUGGINGFACE_API_TOKEN")
)

if token:
    print("✓ Token Found")
    print("Token Prefix:", token[:10] + "...")
else:
    print("✗ Token NOT FOUND")
    exit()

print("=" * 60)

# -----------------------------
# API Details
# -----------------------------
API_URL = "https://router.huggingface.co/v1/chat/completions"

MODEL = "openai/gpt-oss-20b"
# MODEL = "openai/gpt-oss-120b"

headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json",
}

payload = {
    "model": MODEL,
    "messages": [
        {
            "role": "user",
            "content": "Say Hello in one sentence."
        }
    ],
    "max_tokens": 50,
}

print("Testing Model:", MODEL)
print("=" * 60)

try:

    response = requests.post(
        API_URL,
        headers=headers,
        json=payload,
        timeout=60,
    )

    print("HTTP Status:", response.status_code)
    print()

    print("Raw Response")
    print("-" * 60)
    print(response.text)
    print("-" * 60)

    if response.status_code == 200:

        data = response.json()

        print("\nSUCCESS!\n")

        print(data["choices"][0]["message"]["content"])

    else:

        print("\nAPI ERROR")

except Exception as e:

    print("\nEXCEPTION OCCURRED")

    print(type(e).__name__)

    print(e)