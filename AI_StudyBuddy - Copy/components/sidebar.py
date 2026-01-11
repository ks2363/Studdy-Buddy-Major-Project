# components/sidebar.py
import streamlit as st
import time

def sidebar_ui():
    """
    Builds the sidebar for StudyBuddy with mode selection, Quizzer sub-modes, and controls.
    Returns:
        tuple: (selected_mode, selected_sub_mode)
    """
    st.sidebar.title("⚙️ StudyBuddy Settings")

    # API info
    st.sidebar.markdown("### 🔑 Current Model")
    st.sidebar.info("Gemini 2.5 Flash")

    # Main mode selection
    st.sidebar.markdown("### 🧩 Choose a Mode")
    selected_mode = st.sidebar.radio(
        "Pick a core function:",
        ["💡 Explainer", "📰 Summarizer", "🧩 Quizzer"],
        index=0
    )

    # Quizzer sub-mode selection
    selected_sub_mode = None
    if selected_mode == "🧩 Quizzer":
        st.sidebar.markdown("### ✨ Quizzer Options")
        selected_sub_mode = st.sidebar.radio(
            "Select an action:",
            [
                "📝 Generate Questions",
                "📖 Solve Questions",
                "✅ Evaluate Answers"
            ],
            index=0
        )

    st.sidebar.markdown("---")
    # New Chat button
    if st.sidebar.button("🆕 Start Fresh Chat"):
        st.session_state.messages = []
        placeholder = st.sidebar.empty()
        with placeholder.container():
            st.success("🟢 New chat session started!")
        time.sleep(2)
        placeholder.empty()

    st.sidebar.markdown("---")
    st.sidebar.caption("✨ AI StudyBuddy — Smart Study Assistant")

    return selected_mode, selected_sub_mode


