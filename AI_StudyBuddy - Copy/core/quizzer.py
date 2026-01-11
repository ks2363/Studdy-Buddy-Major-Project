# core/quizzer.py
"""
Quiz module for StudyBuddy.
Generates questions, solves them, and evaluates user answers using Gemini API.
"""

from utils.gemini_helper import generate_response


def generate_questions(content: str, chat_context: str = "") -> str:
    """
    Create a variety of quiz questions based on the given content.

    Args:
        content (str): Text or topic to generate questions from.
        chat_context (str): Optional previous chat context for continuity.

    Returns:
        str: Formatted quiz questions with numbered answers at the end.
    """
    prompt = f"""
You are StudyBuddy, an academic quiz creator.

Context:
{chat_context}

Content/Topic:
{content}

Instructions:
- Generate multiple question types: Multiple Choice, True/False, Fill-in-the-Blank, Short Answer.
- Number all questions clearly.
- Provide hints if useful.
- Do NOT reveal answers inline; instead, create a numbered answer key after all questions.
- Format in Markdown for clarity.
"""
    return generate_response(prompt.strip())


def solve_questions(questions_text: str, chat_context: str = "", word_limit: int = 100) -> str:
    """
    Solve provided exam-style questions with appropriate word length.

    Args:
        questions_text (str): Questions to be answered.
        chat_context (str): Previous chat context for reference.
        word_limit (int): Optional word count guide for answers.

    Returns:
        str: Detailed answers in Markdown format.
    """
    prompt = f"""
You are StudyBuddy, an AI question solver.

Questions:
{questions_text}

Previous context:
{chat_context}

Instructions:
- Adapt answer length based on type:
  • Very short (0.5–1 mark): 25–40 words
  • Short (2–3 marks): 90–130 words
  • Long (4–5 marks): 160–220 words
- Mention diagrams/visual cues if relevant.
- Number each answer; use Markdown formatting (bold, bullets, headings).
- Follow any word_limit provided.
"""
    return generate_response(prompt.strip())


def evaluate_answers(questions_text: str, user_answers: str, chat_context: str = "") -> str:
    """
    Evaluate user's answers, provide feedback, and assign scores.

    Args:
        questions_text (str): Original questions.
        user_answers (str): Answers submitted by the user.
        chat_context (str): Optional prior chat context.

    Returns:
        str: Feedback including correctness, improvements, scores, and tips.
    """
    prompt = f"""
You are StudyBuddy, an AI answer evaluator.

Questions:
{questions_text}

User Answers:
{user_answers}

Previous chat context:
{chat_context}

Instructions:
- For each answer: mark correct/incorrect.
- Provide detailed improvement tips, missing points, examples.
- Assign marks per question and summarize overall strengths/weaknesses.
- Use concise numbered feedback.
"""
    return generate_response(prompt.strip())

