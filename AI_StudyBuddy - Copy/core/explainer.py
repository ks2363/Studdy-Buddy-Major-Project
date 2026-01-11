# core/explainer.py
"""
Explainer module for StudyBuddy.
Generates clear, concise explanations for academic concepts using Gemini API.
"""

from utils.gemini_helper import generate_response


def explain_concept(topic: str, previous_context: str = "") -> str:
    """
    Generate an easy-to-understand explanation of a topic,
    leveraging previous conversation context if available.

    Args:
        topic (str): The topic, concept, or question to explain.
        previous_context (str): Optional recent chat for context.

    Returns:
        str: Markdown-formatted explanation.
    """
    prompt = f"""
You are StudyBuddy, an AI teaching assistant.

[Context from previous conversation:]
{previous_context}

[Topic / Question to explain:]
{topic}

Guidelines:
- If this is a concept (e.g., "Heap Sort", "Normalization in DBMS"):
    - Start with a simple definition or relatable analogy.
    - Include step-by-step breakdowns or key points in bullets.
    - Highlight common errors or misconceptions.
    - End with 2-3 quick 'Key Takeaways' for review.
- If the input seems instructional (e.g., "make a quiz", "summarize this"):
    - Reply politely suggesting the relevant mode: Quizzer or Summarizer.
- Keep explanations concise and clear; avoid unnecessary jargon.
- Use Markdown to structure headings, bullets, and emphasis.
"""
    return generate_response(prompt.strip())
