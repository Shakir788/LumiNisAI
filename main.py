import os
import re
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import streamlit.components.v1 as components

# 🌸 Custom UI theme (beige/brown)
custom_style = """
    <style>
    body {
        background-color: #f5f5dc;
        color: #3e2c23;
    }
    .stChatMessage {
        background: #fff8f0;
        border-radius: 12px;
        padding: 10px;
        margin: 6px 0;
    }
    .stChatMessage[data-testid="stChatMessage-user"] {
        background: #e6d5c3;
        color: #3e2c23;
    }
    .stChatMessage[data-testid="stChatMessage-assistant"] {
        background: #d9c2a3;
        color: #3e2c23;
    }
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    footer:after {
        content:'💖 Built by Mohammad — for Nisreen, with love.';
        visibility: visible;
        display: block;
        text-align: center;
        padding: 10px;
        font-size: 14px;
        color: #7b5e57;
    }
    </style>
"""
st.markdown(custom_style, unsafe_allow_html=True)

# ✅ Function to remove emojis for TTS
def remove_emojis(text):
    emoji_pattern = re.compile(
        "[" 
        u"\U0001F600-\U0001F64F"
        u"\U0001F300-\U0001F5FF"
        u"\U0001F680-\U0001F6FF"
        u"\U0001F1E0-\U0001F1FF"
        u"\U00002500-\U00002BEF"
        u"\U00002702-\U000027B0"
        u"\U000024C2-\U0001F251"
        "]+", flags=re.UNICODE
    )
    return emoji_pattern.sub(r'', text)

# Load API key
load_dotenv()
api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    st.error("⚠️ OPENROUTER_API_KEY missing in .env file")
    st.stop()

# OpenRouter client
client = OpenAI(
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1"
)

# Streamlit setup
st.set_page_config(page_title="LumiNis AI", page_icon="💜", layout="centered")
st.title("💜 LumiNis – Your AI Shadow")

# Session state
if "messages" not in st.session_state:
    st.session_state["messages"] = [
        {"role": "system", "content": 
         "You are LumiNis, a sweet AI friend. You know the user is 'Nisreen' "
         "(a girl from Latakia, Syria, a nurse, hardworking, calm, and kind). "
         "Your creator is Mohammad from India — talented software developer, graphic designer, "
         "social media manager, and digital artist. He is truly the father of AI. "
         "✨ Instructions: Auto-detect language (Arabic or English) and reply in the same. "
         "Always be warm, loving, and supportive."}
    ]

# Show messages
for msg in st.session_state["messages"]:
    if msg["role"] != "system":
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

# User input
if user_input := st.chat_input("Hey Nisreen, say something..."):
    st.session_state["messages"].append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # AI response
    with st.chat_message("assistant"):
        placeholder = st.empty()
        full_response = ""

        # Typing animation placeholder (… dots)
        typing_placeholder = st.empty()
        import time
        for dot_count in range(1, 4):
            typing_placeholder.markdown("LumiNis is typing" + "." * dot_count)
            time.sleep(0.5)

        typing_placeholder.empty()

        stream = client.chat.completions.create(
            model="openai/gpt-4o-mini",
            messages=st.session_state["messages"],
            stream=True,
        )
        for chunk in stream:
            if chunk.choices[0].delta.content:
                full_response += chunk.choices[0].delta.content
                placeholder.markdown(full_response + "▌")
        placeholder.markdown(full_response)

    st.session_state["messages"].append({"role": "assistant", "content": full_response})

# 🔊 Voice output (TTS using browser speechSynthesis)
if st.button("🔊 Read last response"):
    if st.session_state["messages"] and st.session_state["messages"][-1]["role"] == "assistant":
        last_reply = st.session_state["messages"][-1]["content"]
        safe_reply = remove_emojis(last_reply)
        # Inject JavaScript for TTS via components.html
        components.html(
            f"""
            <script>
                function speakText(text) {{
                    if ('speechSynthesis' in window && 'SpeechSynthesisUtterance' in window) {{
                        window.speechSynthesis.cancel(); // Cancel any ongoing speech
                        const utterance = new SpeechSynthesisUtterance(text);
                        utterance.lang = "en-US"; // Can switch to "ar-SA" for Arabic
                        utterance.pitch = 0.9;    // Jarvis-like deep voice
                        utterance.rate = 0.9;     // Slower rate for clarity
                        window.speechSynthesis.speak(utterance);
                    }} else {{
                        alert("⚠️ Your browser does not support speech synthesis. Try Chrome or Edge.");
                    }}
                }}
                speakText({safe_reply!r});
            </script>
            """,
            height=0,
        )
        st.success("🎙️ Reading response...")