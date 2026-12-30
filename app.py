import os
import requests

# 1. Get text from the user
text = input("Enter your paragraph: ")

# 2. Count words and characters
words = len(text.split())
characters = len(text)

print("\nWords:", words)
print("Characters:", characters)

# 3. Get the Groq API key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("Error: GROQ_API_KEY is missing!")
else:
    # 4. Call the AI API
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {"Authorization": f"Bearer {api_key}"}
    data = {
        "model": "openai/gpt-oss-120b",
        "messages": [{"role": "user", "content": "Explain in simple words: " + text}]
    }

    response = requests.post(url, headers=headers, json=data)
    answer = response.json()["choices"][0]["message"]["content"]

    print("\nAI Explanation:")
    print(answer)
    
