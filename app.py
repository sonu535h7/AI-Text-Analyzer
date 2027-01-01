import os
import requests
import streamlit as st

st.set_page_config(page_title="AI Text Analyzer", page_icon="📝", layout="centered")
st.title("📝 AI Text Analyzer")
st.write("Analyze word and character counts and get an instant AI explanation.")

api_key = st.secrets.get("GROQ_API_KEY", os.environ.get("GROQ_API_KEY", ""))


def get_available_model(key):
    res = requests.get(
        "https://api.groq.com/openai/v1/models",
        headers={"Authorization": f"Bearer {key}"},
        timeout=15,
    )
    res.raise_for_status()
    models = [
        m["id"]
        for m in res.json().get("data", [])
        if "whisper" not in m["id"] and "guard" not in m["id"] and "tts" not in m["id"]
    ]
    return models[0] if models else None


text = st.text_area("Enter your paragraph:", height=150, placeholder="Type or paste text here...")

if st.button("Analyze"):
    if not text.strip():
        st.warning("Please enter some text to analyze.")
    else:
        words = len(text.split())
        chars = len(text)

        col1, col2 = st.columns(2)
        col1.metric("Words", words)
        col2.metric("Characters", chars)

        if not api_key:
            st.error("GROQ_API_KEY is missing. Add it in Streamlit App Settings → Secrets.")
        else:
            with st.spinner("Generating AI explanation..."):
                try:
                    model = get_available_model(api_key)
                    if not model:
                        st.error("No chat models are available for this Groq API key.")
                    else:
                        response = requests.post(
                            "https://api.groq.com/openai/v1/chat/completions",
                            headers={
                                "Authorization": f"Bearer {api_key}",
                                "Content-Type": "application/json",
                            },
                            json={
                                "model": model,
                                "messages": [
                                    {
                                        "role": "user",
                                        "content": f"Explain this text in simple, clear language:\n\n{text}",
                                    }
                                ],
                            },
                            timeout=30,
                        )
                        data = response.json()
                        if response.status_code == 200:
                            st.subheader("AI Explanation")
                            st.caption(f"Model used: `{model}`")
                            st.write(data["choices"][0]["message"]["content"])
                        else:
                            st.error(f"Groq API error ({model}): {data}")
                except Exception as e:
                    st.error(f"Error calling Groq API: {e}")
