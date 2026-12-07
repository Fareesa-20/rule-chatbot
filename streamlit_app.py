import streamlit as st
from bot_engine import get_reply

st.set_page_config(page_title="CodSoft AI Chatbot", page_icon="🤖", layout="centered")

st.markdown(
    """
    <style>
      .stApp {
        background: linear-gradient(135deg, #fdf8f2 0%, #f4ebe1 50%, #ede4f5 100%);
        color: #3d3447;
      }

      /* Remove dark background from bottom chat input wrapper */
      [data-testid="stBottom"],
      [data-testid="stBottom"] > div {
        background: transparent !important;
      }

      [data-testid="stChatInput"] > div {
        background-color: #fffdf9 !important;
        border: 1px solid #d9c8e8 !important;
        border-radius: 999px !important;
        box-shadow: 0 6px 20px rgba(92, 75, 110, 0.1) !important;
      }

      [data-testid="stChatInput"] textarea {
        color: #3d3447 !important;
        caret-color: #8b6fe8 !important;
      }

      [data-testid="stChatInput"] textarea::placeholder {
        color: #9687a6 !important;
      }

      [data-testid="stChatInput"] button {
        color: #8b6fe8 !important;
      }

      /* Warm pastel buttons instead of dark boxes */
      .stButton > button {
        background: #fffdf9 !important;
        color: #4a3d5c !important;
        border: 1px solid #dfd1ea !important;
        border-radius: 999px !important;
        font-weight: 500 !important;
        box-shadow: 0 3px 10px rgba(92, 75, 110, 0.06) !important;
        transition: all 0.2s ease !important;
      }

      .stButton > button:hover {
        background: linear-gradient(135deg, #b8a4f8, #9d84ec) !important;
        color: #ffffff !important;
        border-color: transparent !important;
      }

      /* Crisp readable text inside chat bubbles */
      [data-testid="stChatMessage"] {
        background-color: rgba(255, 253, 249, 0.72) !important;
        border: 1px solid #eadfd3 !important;
        border-radius: 18px !important;
        padding: 10px 14px !important;
      }

      [data-testid="stChatMessage"] p,
      [data-testid="stChatMessage"] div,
      [data-testid="stChatMessage"] span {
        color: #3d3447 !important;
      }

      .chat-header {
        background: linear-gradient(135deg, #b8a4f8, #9d84ec);
        color: #ffffff;
        padding: 18px 22px;
        border-radius: 20px;
        margin-bottom: 14px;
        box-shadow: 0 10px 24px rgba(139, 111, 232, 0.2);
      }

      .chat-header h2 {
        margin: 0;
        font-size: 21px;
        color: #ffffff !important;
      }

      .chat-header p {
        margin: 4px 0 0 0;
        font-size: 13px;
        color: rgba(255, 255, 255, 0.94) !important;
      }

      .meta-tag {
        font-size: 11px;
        color: #7c6f8c !important;
        margin-top: 4px;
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
