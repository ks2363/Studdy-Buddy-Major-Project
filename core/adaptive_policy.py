# core/adaptive_policy.py
"""
Implements a contextual bandit–style policy.
Chooses how content should be adapted.
"""

def select_learning_strategy(learner_context: dict) -> str:
    """
    Select learning strategy based on learner context.
    """

    level = learner_context["level"]
    score = learner_context["score"]

    # Contextual decision rules (Bandit arms)
    if level == "beginner":
        return "simple_explanations_with_examples"

    if level == "intermediate":
        return "balanced_explanation_and_questions"

    if level == "advanced":
        return "exam_focused_and_application_oriented"

    # Fallback
    return "general_summary"
