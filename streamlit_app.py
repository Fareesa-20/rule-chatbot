import streamlit as st
from bot_engine import get_reply

st.set_page_config(page_title="CodSoft AI Chatbot", page_icon="🤖", layout="centered")

# Warm cream, beige & pastel violet styling
st.markdown(
    """
    <style>
      .stApp {
        background: linear-gradient(135deg, #fdf8f2 0%, #f4ebe1 50%, #ede4f5 100%);
        color: #3d3447;
      }
      .chat-header {
        background: linear-gradient(135deg, #b8a4f8, #9d84ec);
        color: #ffffff;
        padding: 16px 20px;
        border-radius: 18px;
        margin-bottom: 14px;
        box-shadow: 0 8px 20px rgba(139, 111, 232, 0.18);
      }
      .chat-header h2 {
        margin: 0;
        font-size: 20px;
        color: #ffffff;
      }
      .chat-header p {
        margin: 4px 0 0 0;
        font-size: 13px;
        opacity: 0.92;
      }
      .meta-tag {
        font-size: 11px;
        color: #7c6f8c;
        margin-top: -6px;
        margin-bottom: 10px;
      }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="chat-header">
      <h2>Rule-Based Chatbot</h2>
      <p>Online • CodSoft Task 1 • Cream &amp; Pastel Violet Theme</p>
    </div>
    """,
    unsafe_allow_html=True,
)

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hey! I'm your rule-based assistant. Tap a quick prompt below or type a message!",
            "meta": None,
        }
    ]

# Quick suggestion buttons
cols = st.columns(4)
prompts = ["What is CodSoft?", "What is Task 1?", "Tell me a joke", "Help"]
clicked_prompt = None
for col, prompt_text in zip(cols, prompts):
    if col.button(prompt_text, use_container_width=True):
        clicked_prompt = prompt_text

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])
        if msg.get("meta"):
            st.markdown(f"<div class='meta-tag'>{msg['meta']}</div>", unsafe_allow_html=True)

user_query = st.chat_input("Type a message...") or clicked_prompt

if user_query:
    st.session_state.messages.append({"role": "user", "content": user_query, "meta": None})
    with st.chat_message("user"):
        st.write(user_query)

    result = get_reply(user_query)
    meta_text = f"intent: {result['intent']} ({result['confidence']})"
    st.session_state.messages.append(
        {"role": "assistant", "content": result["reply"], "meta": meta_text}
    )
    with st.chat_message("assistant"):
        st.write(result["reply"])
        st.markdown(f"<div class='meta-tag'>{meta_text}</div>", unsafe_allow_html=True)