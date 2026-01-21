# core/explainer.py
"""
Explainer module for StudyBuddy.
Generates adaptive explanations based on learner profile.
"""

from utils.gemini_helper import generate_response

# 🔹 Adaptive imports
from core.learner_model import LearnerProfile
from core.adaptive_policy import select_learning_strategy
from core.adaptive_prompt import build_adaptive_prompt
from core.interaction_logger import log_interaction


def explain_concept(topic: str, previous_context: str = "") -> str:
    """
    Generate an adaptive, easy-to-understand explanation of a topic.

    Args:
        topic (str): Topic or question to explain.
        previous_context (str): Optional recent chat context.

    Returns:
        str: Markdown-formatted explanation.
    """

    # ---- STEP 1: Learner profiling ----
    learner = LearnerProfile()
    learner_context = learner.as_context()

    # ---- STEP 2: Strategy selection ----
    strategy = select_learning_strategy(learner_context)

    # ---- STEP 3: Build adaptive prompt ----
    content = f"""
Previous conversation context:
{previous_context}

Topic / Question:
{topic}
"""

    adaptive_prompt = build_adaptive_prompt(content, strategy)

    # ---- STEP 4: Log interaction ----
    log_interaction(
        mode="explainer",
        learner_context=learner_context,
        strategy=strategy
    )

    return generate_response(adaptive_prompt.strip())
