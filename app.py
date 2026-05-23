import streamlit as st
from agent import run_smart_query
from utils import setup_environment, analyze_image_with_groq
import os

# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="Personal AI Agent",
    page_icon="🤖",
    layout="wide"
)

# -------------------- SESSION --------------------
def initialize_session_state():
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "api_key" not in st.session_state:
        st.session_state.api_key = os.getenv("GROQ_API_KEY")

# -------------------- SIDEBAR --------------------
def sidebar_settings():
    with st.sidebar:
        st.title("⚙️ Settings")

        api_key = st.text_input("Groq API Key", type="password")

        if api_key:
            st.session_state.api_key = api_key
            os.environ["GROQ_API_KEY"] = api_key

        temperature = st.slider("Temperature", 0.0, 1.0, 0.7)

        if st.button("🗑️ Clear Chat"):
            st.session_state.messages = []
            st.rerun()

        return temperature

# -------------------- CHAT HISTORY --------------------
def display_chat():
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

# -------------------- IMAGE --------------------
def handle_image_upload():
    uploaded = st.file_uploader("Upload image", type=["jpg", "png"])

    if uploaded:
        st.image(uploaded)

        if st.button("Analyze Image"):
            try:
                result = analyze_image_with_groq(
                    uploaded,
                    "",
                    st.session_state.api_key
                )
                st.session_state.messages.append({"role": "assistant", "content": result})
                st.rerun()
            except:
                st.error("Image analysis failed")

# -------------------- MAIN --------------------
def main():
    initialize_session_state()
    temperature = sidebar_settings()

    st.title("🤖 Personal AI Agent")
    st.caption("Smart assistant with reasoning & tools")

    display_chat()

    with st.expander("📷 Upload Image"):
        handle_image_upload()

    if prompt := st.chat_input("Ask me anything..."):

        # Check API key
        if not st.session_state.api_key:
            st.warning("Please enter API key in sidebar")
            return

        # Add user message
        st.session_state.messages.append({"role": "user", "content": prompt})

        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    response = run_smart_query(prompt)
                    st.markdown(response)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": response
                    })

                except:
                    st.markdown("⚠️ Something went wrong. Try again.")

# -------------------- RUN --------------------
if __name__ == "__main__":
    main()