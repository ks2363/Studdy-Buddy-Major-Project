# core/summarizer.py
"""
Summarizer module for StudyBuddy.
Generates concise, exam-ready summaries from study material.
"""

from utils.gemini_helper import generate_response


def summarize_text(
    content: str,
    chat_context: str = "",
    user_focus: str = "",
    extra_instruction: str = ""
) -> str:
    """
    Produce a structured summary of study material, optionally focusing on specific points.

    Args:
        content (str): The text to summarize.
        chat_context (str): Optional previous chat context for continuity.
        user_focus (str): User-specified focus (legacy support).
        extra_instruction (str): New preferred instruction to guide the summary.

    Returns:
        str: Markdown-formatted summary suitable for revision or exam prep.
    """
    # Guard against too short text
    if not content or len(content.strip()) < 50:
        return "⚠️ The text is too short to summarize. Please provide more content."

    # Prefer extra_instruction over legacy user_focus
    instruction = extra_instruction.strip() if extra_instruction else user_focus.strip()

    prompt = f"""
You are StudyBuddy, an academic summary AI.

- If text is <50 words, respond: "This text is too short to summarize. Provide longer content."
- Otherwise, create a concise, exam-friendly summary using bullet points:
  - Core definitions
  - Key points or concepts
  - Important formulas or diagrams (if any)
  - Applications or examples
  - 2–3 practice/follow-up questions

Additional instructions (adapt output accordingly):
{instruction}

Reference prior chat context:
{chat_context}

Content to summarize:
{content}
"""
    return generate_response(prompt.strip())
