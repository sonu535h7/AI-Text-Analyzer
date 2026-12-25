
import subprocess
import requests
import os

print("===== AI TEXT ANALYZER =====")

# Get text from user
text = input("Enter your paragraph: ")

# Run C++ program
result = subprocess.run(
    ["./analyzer.exe"],
    input=text,
    capture_output=True,
    text=True
)

print("\nTEXT STATISTICS")
print(result.stdout)

# Get API key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing!")

# Groq API connection
url = "https://api.groq.com/openai/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

data = {
    "model": "llama-3.3-70b-versatile",
    "messages": [
        {
            "role": "user",
            "content": "Explain this paragraph in simple words: " + text
        }
    ]
}

response = requests.post(
    url,
    headers=headers,
    json=data,
    timeout=30
)

response.raise_for_status()

answer = response.json()["choices"][0]["message"]["content"]

print("\nAI EXPLANATION")
print(answer)
