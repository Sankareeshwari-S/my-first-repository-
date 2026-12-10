import os
import json
import requests

url = "https://api.groq.com/openai/v1/chat/completions"

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise SystemExit(
        "GROQ_API_KEY is not set. Set it in your terminal before running this file."
    )

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json",
}

payload = {
    # Use a model ID that is currently available in your Groq account.
    "model": "qwen/qwen3.8-27b",
    "messages": [
        {"role": "system", "content": "You are an AI tutor."},
        {"role": "user", "content": "Explain Transformer in simple terms."},
    ],
}

try:
    response = requests.post(
        url,
        headers=headers,
        json=payload,
        timeout=120,
    )
    print("HTTP Status Code:", response.status_code)
    response.raise_for_status()

    result = response.json()
    print(json.dumps(result, indent=4, ensure_ascii=False))

    # Print only the assistant's answer for easy reading.
    print("\\nAssistant answer:")
    print(result["choices"][0]["message"]["content"])

except requests.exceptions.HTTPError as exc:
    print("HTTP error:", exc)
    print("Response body:", response.text)
except requests.exceptions.RequestException as exc:
    print("Network/request error:", exc)
