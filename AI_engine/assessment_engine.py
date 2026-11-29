
import json
import random
import hashlib
import streamlit as st

from AI_engine.question_bank import (
    MCQ_BANK,
    SHORT_ANSWER_BANK,
    INTERVIEW_BANK
)


LEVEL_NAMES = {
    0: "Initial Assessment",
    1: "Level 1 - Applied Understanding",
    2: "Level 2 - Intermediate",
    3: "Level 3 - Practical Challenges"
}


def _stable_seed(role, level, attempt, mode):
    raw = f"{role}-{level}-{attempt}-{mode}"
    return int(hashlib.md5(raw.encode()).hexdigest()[:8], 16)


def _gemini_generate(role, skills, level, mode, count, existing):
    from google import genai
    import os

    try:
        api_key = st.secrets.get("GEMINI_API_KEY", "")
    except Exception:
        api_key = ""

    api_key = api_key or os.getenv("GEMINI_API_KEY", "")

    if not api_key:
        return []

    client = genai.Client(api_key=api_key)

    difficulty = {
        0: "beginner foundational",
        1: "slightly harder application-based",
        2: "intermediate analytical and problem-solving",
        3: "moderately challenging real-world case-based"
    }[level]

    if mode == "mcq":
        output_format = """
Return a JSON array of objects:
[
 {
  "skill": "skill name",
  "question": "question",
  "options": ["A", "B", "C", "D"],
  "answer": "exact correct option",
  "explanation": "short explanation"
 }
]
"""
    else:
        output_format = """
Return a JSON array of objects:
[
 {
  "skill": "skill name",
  "question": "open-ended question"
 }
]
"""

    prompt = f"""
You are creating an assessment for a {role} candidate.

Required skills:
{json.dumps(skills)}

Difficulty:
{difficulty}

Assessment type:
{mode}

Generate exactly {count} unique, relevant questions.

Rules:
- Questions must match the career role.
- Cover different skills where possible.
- Do not repeat these existing questions:
{json.dumps(existing)}
- Use realistic and technically correct questions.
- Avoid vague questions.
- Do not assume professional experience.
- Difficulty should increase gradually.
- For MCQs, use four plausible options and exactly one correct answer.

{output_format}

Return only valid JSON. No Markdown fences.
"""

    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt,
            config={"response_mime_type": "application/json"}
        )

        result = json.loads(response.text)

        if not isinstance(result, list):
            return []

        return result

    except Exception:
        return []


def _bank_mcqs(skills, level):
    questions = []

    for item in MCQ_BANK:
        if item["skill"] in skills and item["difficulty"] <= level + 1:
            questions.append(dict(item))

    return questions


def _make_fallback_mcq(skill, level, index):
    templates = [
        {
            "question": f"Which approach is most appropriate when working with {skill}?",
            "options": [
                "Choose an approach based on the problem requirements",
                "Always use the most complicated method",
                "Ignore input validation",
                "Avoid testing the result"
            ],
            "answer": "Choose an approach based on the problem requirements",
            "explanation": "The correct approach depends on the problem and its constraints."
        },
        {
            "question": f"Why is understanding {skill} important in a {skill} task?",
            "options": [
                "It helps select and apply appropriate techniques",
                "It removes the need for testing",
                "It guarantees every result is correct",
                "It replaces problem analysis"
            ],
            "answer": "It helps select and apply appropriate techniques",
            "explanation": "Understanding the skill helps apply it appropriately."
        }
    ]

    item = dict(templates[index % len(templates)])
    item["skill"] = skill
    item["difficulty"] = level + 1
    return item


def get_assessment_questions(role, skills, level, attempt, mode, count=10):
    """
    Returns questions from the bank first, then AI.
    Results are cached for each role, level and attempt.
    """

    cache_key = (
        role,
        tuple(skills),
        level,
        attempt,
        mode,
        count
    )

    @st.cache_data(show_spinner=False)
    def cached_questions(key):
        role_name, skill_tuple, difficulty, attempt_no, question_mode, total = key

        if question_mode == "mcq":
            bank = _bank_mcqs(list(skill_tuple), difficulty)
        else:
            bank = []

        rng = random.Random(
            _stable_seed(role_name, difficulty, attempt_no, question_mode)
        )

        rng.shuffle(bank)

        selected = bank[:total]

        if question_mode == "mcq":
            existing = [q["question"] for q in selected]
        else:
            existing = []

        remaining = total - len(selected)

        ai_questions = _gemini_generate(
            role_name,
            list(skill_tuple),
            difficulty,
            question_mode,
            remaining,
            existing
        ) if remaining > 0 else []

        for question in ai_questions:
            if question_mode == "mcq":
                if not all(
                    key in question
                    for key in ["skill", "question", "options", "answer"]
                ):
                    continue

                if len(question["options"]) != 4:
                    continue

                if question["answer"] not in question["options"]:
                    continue

            else:
                if not question.get("question"):
                    continue

            question["difficulty"] = difficulty + 1
            selected.append(question)

        # Local fallback ensures the assessment still works if Gemini fails.
        if question_mode == "mcq":
            fallback_index = 0

            while len(selected) < total:
                skill = skill_tuple[fallback_index % len(skill_tuple)]
                selected.append(
                    _make_fallback_mcq(
                        skill,
                        difficulty,
                        fallback_index
                    )
                )
                fallback_index += 1

        else:
            fallback_index = 0

            while len(selected) < total:
                skill = skill_tuple[fallback_index % len(skill_tuple)]
                selected.append({
                    "skill": skill,
                    "question": (
                        f"Explain how you would apply {skill} "
                        f"to solve a practical problem in the role of {role_name}. "
                        "Include an example and explain your reasoning."
                    ),
                    "difficulty": difficulty + 1
                })
                fallback_index += 1

        return selected[:total]

    return cached_questions(cache_key)


def get_initial_written_questions(role, skills, mode, attempt=1):
    questions = []

    if mode == "short":
        for skill in skills:
            if skill in SHORT_ANSWER_BANK:
                questions.append({
                    "skill": skill,
                    "question": SHORT_ANSWER_BANK[skill]
                })

    elif mode == "interview":
        for question in INTERVIEW_BANK.get(role, []):
            questions.append({
                "skill": "Role Knowledge",
                "question": question
            })

    existing = [item["question"] for item in questions]

    needed = 5 - len(questions)

    if needed > 0:
        ai = _gemini_generate(
            role,
            skills,
            0,
            mode,
            needed,
            existing
        )

        questions.extend(ai)

    while len(questions) < 5:
        skill = skills[len(questions) % len(skills)]

        questions.append({
            "skill": skill,
            "question": (
                f"Explain the importance of {skill} for a {role}. "
                "Give an example of how you would use it."
            )
        })

    return questions[:5]


def get_level(attempts, mode, role):
    """
    Level progression:
    All three initial assessments must be completed.
    At least 60% average is required to unlock the next level.
    """

    initial_modes = {
        "MCQ",
        "Short Answer",
        "Mock Interview"
    }

    completed = {
        item["mode"]
        for item in attempts
        if item["role"] == role
        and item["mode"] in initial_modes
    }

    if not initial_modes.issubset(completed):
        return 0

    level = 1

    for current_level in range(1, 4):
        level_modes = [
            item for item in attempts
            if item["role"] == role
            and item["mode"].startswith(f"Level {current_level}")
        ]

        if not level_modes:
            break

        average = sum(
            item["score"] for item in level_modes
        ) / len(level_modes)

        if average >= 60:
            level = min(3, current_level + 1)
        else:
            level = current_level
            break

    return level


def get_level_attempt(attempts, role, level):
    matching = [
        item for item in attempts
        if item["role"] == role
        and item["mode"].startswith(f"Level {level}")
    ]

    return len(matching) + 1
