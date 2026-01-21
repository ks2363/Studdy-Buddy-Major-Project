# core/summarizer.py
"""
Summarizer module for StudyBuddy.
Generates concise, exam-ready summaries with adaptive personalization.
"""

from utils.gemini_helper import generate_response

# 🔹 Adaptive imports
from core.learner_model import LearnerProfile
from core.adaptive_policy import select_learning_strategy
from core.adaptive_prompt import build_adaptive_prompt
from core.interaction_logger import log_interaction


def summarize_text(
    content: str,
    chat_context: str = "",
    user_focus: str = "",
    extra_instruction: str = ""
) -> str:
    """
    Produce a structured, adaptive summary of study material.

    Args:
        content (str): The text to summarize.
        chat_context (str): Optional previous chat context.
        user_focus (str): User-specified focus (legacy support).
        extra_instruction (str): Preferred instruction to guide the summary.

    Returns:
        str: Markdown-formatted adaptive summary.
    """

    # Guard against too short text
    if not content or len(content.strip()) < 50:
        return "⚠️ The text is too short to summarize. Please provide more content."

    # ---- STEP 1: Learner profiling ----
    learner = LearnerProfile()
    learner_context = learner.as_context()

    # ---- STEP 2: Strategy selection (Contextual Bandit) ----
    strategy = select_learning_strategy(learner_context)

    # ---- STEP 3: Instruction preference ----
    instruction = extra_instruction.strip() if extra_instruction else user_focus.strip()

    # Combine content + instruction
    combined_content = f"""
Additional user instruction:
{instruction}

Previous chat context:
{chat_context}

Study material:
{content}
"""

    # ---- STEP 4: Adaptive prompt generation ----
    adaptive_prompt = build_adaptive_prompt(combined_content, strategy)

    # ---- STEP 5: Log interaction (research data) ----
    log_interaction(
        mode="summarizer",
        learner_context=learner_context,
        strategy=strategy
    )

    return generate_response(adaptive_prompt.strip())
