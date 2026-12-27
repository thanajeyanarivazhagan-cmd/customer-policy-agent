import os
import streamlit as st
from agent import new_chat

SHOP = "KedaiKita"  # made-up shop name, change it to yours
SAMPLES = [
    "How much is delivery to Sabah?",
    "Where is my order A1003?",
    "Can I get a refund for order A1002?",
    "Berapa lama penghantaran ke Sarawak?",
]

st.set_page_config(page_title=f"{SHOP} Support", page_icon="🛍️")

st.markdown(
    f"""
    <div style="background:linear-gradient(120deg,#0f766e,#1d4ed8);color:white;
                padding:1.4rem 1.6rem;border-radius:16px;margin-bottom:1rem">
      <div style="font-size:1.8rem;font-weight:700">🛍️ {SHOP} Support</div>
      <div style="opacity:.9">Ask about refunds, delivery, warranty or your order, in English or Malay.</div>
    </div>
    """,
    unsafe_allow_html=True,
)

if not os.environ.get("GEMINI_API_KEY"):
    st.error("Set GEMINI_API_KEY first (see README.md), then restart.")
    st.stop()


def reset():
    st.session_state.client, st.session_state.chat = new_chat()
    st.session_state.history = []


if "chat" not in st.session_state:
    reset()

clicked = None
with st.sidebar:
    st.subheader("Try asking")
    for sample in SAMPLES:
        if st.button(sample, use_container_width=True):
            clicked = sample
    st.divider()
    st.button("🗑️ New chat", on_click=reset, use_container_width=True)
    st.caption("Demo only. All policies and orders are made up.")

AVATARS = {"user": "🙂", "assistant": "🛍️"}

if not st.session_state.history:
    st.chat_message("assistant", avatar=AVATARS["assistant"]).write(
        "Hi! How can I help you today?"
    )

for role, text in st.session_state.history:
    st.chat_message(role, avatar=AVATARS[role]).write(text)

typed = st.chat_input("Type your question")

if question := typed or clicked:
    st.chat_message("user", avatar=AVATARS["user"]).write(question)
    with st.chat_message("assistant", avatar=AVATARS["assistant"]):
        with st.spinner("Checking..."):
            try:
                answer = st.session_state.chat.send_message(question).text or "Sorry, please rephrase."
            except Exception as e:
                answer = f"Error: {e}"
        st.write(answer)
    st.session_state.history += [("user", question), ("assistant", answer)]