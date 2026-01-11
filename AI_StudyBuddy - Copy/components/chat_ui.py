# components/chat_ui.py
import streamlit as st
from core.explainer import explain_concept
from core.summarizer import summarize_text
from core.quizzer import generate_questions, solve_questions, evaluate_answers

def summarize_context(messages, limit=3):
    """
    Get the last few messages as context for the AI.
    """
    recent = messages[-2*limit:]
    return "\n".join(f"{m['role'].capitalize()}: {m['content']}" for m in recent)

def chat_ui(selected_mode, selected_sub_mode=None):
    """
    Main chat interface.
    Handles user messages, AI responses, and feedback.
    """

    # Subheader shows mode and sub-mode dynamically
    subheader_text = f"💬 StudyBuddy Chat — {selected_mode}"
    if selected_sub_mode:
        subheader_text += f" | {selected_sub_mode}"
    st.subheader(subheader_text)

    # Initialize session state for messages
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display previous chat messages
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Chat input
    user_input = st.chat_input("Type your message here…")
    if not user_input:
        return

    # Add user message to session state
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Generate previous context for AI
    context = summarize_context(st.session_state.messages[:-1])

    # Generate assistant response
    assistant_response = ""
    with st.chat_message("assistant"):
        placeholder = st.empty()
        try:
            with st.spinner("🤖 StudyBuddy is thinking…"):
                if selected_mode == "💡 Explainer":
                    assistant_response = explain_concept(user_input, context)

                elif selected_mode == "📰 Summarizer":
                    pdf = st.session_state.get("pdf_content")
                    extra_focus = st.session_state.get("user_focus", "")
                    if pdf:
                        # If short follow-up, include context
                        is_followup = user_input.strip().endswith("?") or len(user_input.split()) <= 12
                        extra_instruction = f"Follow-up: {user_input}" if is_followup else user_input
                        assistant_response = summarize_text(pdf, context, extra_focus, extra_instruction)
                    else:
                        assistant_response = summarize_text(user_input, context)

                elif selected_mode == "🧩 Quizzer":
                    if selected_sub_mode == "📝 Generate Questions":
                        assistant_response = generate_questions(user_input, context)
                    elif selected_sub_mode == "📖 Solve Questions":
                        assistant_response = solve_questions(user_input, context)
                    elif selected_sub_mode == "✅ Evaluate Answers":
                        try:
                            questions, answers = user_input.split("---")
                        except ValueError:
                            questions, answers = user_input, ""
                        assistant_response = evaluate_answers(questions.strip(), answers.strip(), context)
                    else:
                        assistant_response = "⚠️ Unknown Quizzer sub-mode."
                else:
                    assistant_response = "⚠️ Unknown mode selected."

        except Exception as e:
            assistant_response = f"❌ Error occurred: {str(e)}"

        # Display the response
        placeholder.markdown(assistant_response)
        st.code(assistant_response, language="markdown")

    # Append assistant response to session
    st.session_state.messages.append({"role": "assistant", "content": assistant_response})

    # Feedback buttons
    st.markdown("**Was this response helpful?**")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("👍 Helpful", key=f"fb_yes_{len(st.session_state.messages)}"):
            st.success("Thanks for your feedback!")
    with col2:
        if st.button("👎 Not Helpful", key=f"fb_no_{len(st.session_state.messages)}"):
            st.info("Got it! We'll try to improve.")

