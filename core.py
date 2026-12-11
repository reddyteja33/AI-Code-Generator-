"""Core prompt helpers for the AI Code Generator. No UI or API dependency."""

SUPPORTED_LANGUAGES = ("Python", "Java", "C", "C++")


def build_generation_prompt(requirement: str, language: str) -> str:
    """Build a clear, structured instruction for the language model."""
    requirement = requirement.strip()
    if not requirement:
        raise ValueError("Please enter a programming requirement.")
    if language not in SUPPORTED_LANGUAGES:
        raise ValueError(f"Unsupported language: {language}")

    return f"""You are an experienced programming tutor. Create a correct, beginner-friendly solution.

USER REQUIREMENT:
{requirement}

TARGET LANGUAGE: {language}

Return the answer using these exact Markdown headings:
## 1. Understanding the Requirement
## 2. Algorithm
## 3. Source Code
## 4. Line-by-Line Explanation
## 5. Programming Concepts Used
## 6. Sample Input and Expected Output
## 7. Time and Space Complexity
## 8. How to Run the Program

Rules:
- Put the complete, executable source code in one fenced code block labelled with the correct language.
- Explain important lines in the same order as the code. Do not skip meaningful lines.
- State assumptions and edge cases where relevant.
- Give sample input and output that match the code exactly.
- Explain complexity accurately; distinguish auxiliary space from input storage when useful.
- Do not claim that code was executed or tested unless it actually was.
- If the requirement is ambiguous, state a reasonable assumption before solving it.
"""


def build_revision_prompt(requirement: str, language: str, previous_answer: str, change_request: str) -> str:
    """Build a follow-up prompt that revises the existing solution."""
    change_request = change_request.strip()
    if not change_request:
        raise ValueError("Please describe the change you want.")
    return f"""Revise the existing programming solution according to the user's follow-up request.

Original requirement: {requirement}
Target language: {language}

Existing answer:
{previous_answer}

Follow-up request:
{change_request}

Return the complete updated answer, not just a patch. Keep the same sections:
1. Understanding the Requirement
2. Algorithm
3. Source Code
4. Line-by-Line Explanation
5. Programming Concepts Used
6. Sample Input and Expected Output
7. Time and Space Complexity
8. How to Run the Program

Ensure the updated code and explanation agree. Use one complete fenced code block.
"""
