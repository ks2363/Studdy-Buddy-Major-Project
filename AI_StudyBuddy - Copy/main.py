import streamlit as st
from components.sidebar import sidebar_ui
from components.chat_ui import chat_ui
from components.pdf_handler import handle_pdf_upload

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------
st.set_page_config(
    page_title="Adaptive StudyBuddy",
    page_icon="🧠",
    layout="wide"
)

# --------------------------------------------------
# Session State Initialization (Research Additions)
# --------------------------------------------------

# PDF-related state
if "pdf_content" not in st.session_state:
    st.session_state.pdf_content = None

if "user_focus" not in st.session_state:
    st.session_state.user_focus = ""

# Learner modeling state (NEW)
if "learning_level" not in st.session_state:
    st.session_state.learning_level = "Beginner"  # Beginner | Intermediate | Advanced

if "interaction_count" not in st.session_state:
    st.session_state.interaction_count = 0

if "stress_score" not in st.session_state:
    st.session_state.stress_score = 0  # increases with confusion/frustration signals

if "last_user_query" not in st.session_state:
    st.session_state.last_user_query = ""

# --------------------------------------------------
# Sidebar UI
# --------------------------------------------------
# Returns selected_mode and selected_sub_mode
selected_mode, selected_sub_mode = sidebar_ui()

# --------------------------------------------------
# Main Header
# --------------------------------------------------
st.title("🧠 Adaptive StudyBuddy")
st.caption(
    "An AI-powered adaptive learning assistant with learner modeling "
    "and mental well-being awareness."
)

st.divider()

# --------------------------------------------------
# PDF Upload Section
# --------------------------------------------------
st.markdown("### 📚 Upload Study Material (Optional)")

pdf_text, user_focus, summarize_clicked = handle_pdf_upload()

if summarize_clicked and pdf_text:
    st.session_state.pdf_content = pdf_text
    st.session_state.user_focus = user_focus

    # Reset learner interaction stats for new material
    st.session_state.interaction_count = 0
    st.session_state.stress_score = 0

    st.success("✅ Study material loaded. Adaptive learning session started.")

st.divider()

# --------------------------------------------------
# Adaptive Chat Interface
# --------------------------------------------------
# chat_ui will:
# - Use learning_level
# - Update interaction_count
# - Adjust responses dynamically
chat_ui(
    selected_mode=selected_mode,
    selected_sub_mode=selected_sub_mode
)

# --------------------------------------------------
# Footer (Research Transparency)
# --------------------------------------------------
with st.expander("ℹ️ Learning Session Info"):
    st.write("**Learning Level:**", st.session_state.learning_level)
    st.write("**Interactions:**", st.session_state.interaction_count)
    st.write("**Stress Indicator:**", st.session_state.stress_score)
