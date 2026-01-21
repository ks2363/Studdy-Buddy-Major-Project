# core/adaptive_prompt.py
"""
Builds adaptive prompts for the LLM
based on selected learning strategy.
"""

def build_adaptive_prompt(content: str, strategy: str) -> str:
    base_instruction = "You are Study Buddy, an adaptive AI tutor."

    if strategy == "simple_explanations_with_examples":
        instruction = """
Explain concepts in very simple terms.
Use real-life analogies.
Avoid heavy jargon.
"""

    elif strategy == "balanced_explanation_and_questions":
        instruction = """
Explain concepts clearly.
Include short examples.
Add 2–3 practice questions.
"""

    elif strategy == "exam_focused_and_application_oriented":
        instruction = """
Give exam-oriented explanations.
Use bullet points and definitions.
Include application-based questions.
"""

    else:
        instruction = "Provide a clear and structured explanation."

    return f"""
{base_instruction}

Strategy:
{instruction}

Content:
{content}
"""
