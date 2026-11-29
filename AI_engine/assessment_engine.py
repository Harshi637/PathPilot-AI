
# AI_engine/assessment_engine.py

import random
import re

from AI_engine.question_bank import (
    MCQ_BANK,
    SHORT_BANK,
    INTERVIEW_BANK,
)

LEVEL_NAMES = {
    0: "Initial Assessment",
    1: "Level 1 - Beginner",
    2: "Level 2 - Intermediate",
    3: "Level 3 - Advanced",
}


def normalize(value):
    return re.sub(r"[^a-z0-9]", "", str(value).lower())


def match_skill(skill, bank):
    target = normalize(skill)

    if target in [normalize(item) for item in bank]:
        for item in bank:
            if normalize(item) == target:
                return item

    aliases = {
        "datastructure": "Data Structures",
        "datastructures": "Data Structures",
        "dsa": "Data Structures",
        "ml": "Machine Learning",
        "ai": "Generative AI",
        "genai": "Generative AI",
        "linearalgebra": "Linear Algebra",
        "webdevelopment": "HTML/CSS",
        "frontend": "HTML/CSS",
        "datavisualisation": "Data Visualization",
        "datavisualization": "Data Visualization",
        "ux": "UI/UX Design",
        "uiux": "UI/UX Design",
    }

    alias = aliases.get(target)

    if alias and alias in bank:
        return alias

    for item in bank:
        item_normalized = normalize(item)
        if target in item_normalized or item_normalized in target:
            return item

    return None


def _select_skills(skills, bank):
    selected = []

    for skill in skills or []:
        matched = match_skill(skill, bank)

        if matched and matched not in selected:
            selected.append(matched)

    if not selected:
        selected = list(bank.keys())

    return selected


def _make_fallback_mcq(skill, level, number):
    question_text = (
        f"Which approach is most appropriate when working with {skill}?"
    )

    options = [
        "Apply the relevant concepts and verify the result",
        "Ignore the problem requirements",
        "Choose an answer without checking",
        "Avoid testing the result",
    ]

    return {
        "id": f"fallback_{normalize(skill)}_{level}_{number}",
        "skill": skill,
        "question": question_text,
        "options": options,
        "answer": options[0],
        "explanation": (
            f"A good {skill} workflow involves applying the correct "
            "concepts and verifying the result."
        ),
        "difficulty": level + 1,
    }


def get_assessment_questions(
    role,
    skills,
    level=0,
    attempt=1,
    mode="mcq",
    count=10,
):
    mode = str(mode).lower()
    skills = skills or []

    if mode != "mcq":
        return get_initial_written_questions(
            role, skills, mode, attempt
        )[:count]

    selected_skills = _select_skills(skills, MCQ_BANK)

    questions = []

    for skill in selected_skills:
        bank_questions = MCQ_BANK[skill]

        for item in bank_questions:
            question = dict(item)
            question["skill"] = skill
            question["difficulty"] = level + 1
            question["id"] = (
                f"{normalize(skill)}_{level}_{attempt}_"
                f"{len(questions)}"
            )
            questions.append(question)

    # Rotate question order between attempts and levels.
    seed = f"{role}_{level}_{attempt}_{mode}"
    random.Random(seed).shuffle(questions)

    # Repeat curated questions with different ordering if necessary.
    if questions:
        original = list(questions)
        while len(questions) < count:
            for item in original:
                duplicate = dict(item)
                duplicate["id"] = (
                    f"{item['id']}_repeat_{len(questions)}"
                )
                questions.append(duplicate)

                if len(questions) >= count:
                    break

    # Unknown skills still receive a visible fallback question.
    while len(questions) < count:
        skill = (
            skills[len(questions) % len(skills)]
            if skills else "General Knowledge"
        )
        questions.append(
            _make_fallback_mcq(skill, level, len(questions))
        )

    return questions[:count]


def get_initial_written_questions(
    role,
    skills,
    mode="short",
    attempt=1,
):
    mode = str(mode).lower()

    if "interview" in mode:
        bank = INTERVIEW_BANK
    else:
        bank = SHORT_BANK

    selected_skills = _select_skills(skills, bank)

    questions = []

    for skill in selected_skills:
        questions.append({
            "skill": skill,
            "question": bank[skill],
            "difficulty": 1,
        })

    # Ensure exactly five questions.
    if not questions:
        questions = [{
            "skill": "General",
            "question": "Explain the key concepts related to your target role.",
            "difficulty": 1,
        }]

    original = list(questions)

    while len(questions) < 5:
        item = original[(len(questions) - len(original)) % len(original)]
        questions.append({
            "skill": item["skill"],
            "question": (
                item["question"]
                + " Give a practical example to support your answer."
            ),
            "difficulty": 1,
        })

    return questions[:5]


def _attempts_for(history, role, mode):
    return [
        item for item in history
        if item.get("role") == role
        and item.get("mode") == mode
    ]


def get_level(history, mode, role):
    """
    Returns the highest unlocked level.

    Initial assessments require MCQ, Short Answer and Mock Interview.
    Their average score must be at least 60%.
    Each later level follows the same three-assessment rule.
    """

    required_modes = [
        "MCQ",
        "Short Answer",
        "Mock Interview",
    ]

    role_history = [
        item for item in (history or [])
        if item.get("role") == role
    ]

    initial = {}

    for required in required_modes:
        matching = _attempts_for(role_history, role, required)

        if matching:
            initial[required] = matching[-1]

    if len(initial) < 3:
        return 0

    initial_average = sum(
        float(initial[item].get("score", 0))
        for item in required_modes
    ) / 3

    if initial_average < 60:
        return 0

    unlocked = 1

    for level in range(1, 3):
        level_modes = [
            f"Level {level} MCQ",
            f"Level {level} Short Answer",
            f"Level {level} Mock Interview",
        ]

        latest = {}

        for required in level_modes:
            matching = _attempts_for(role_history, role, required)

            if matching:
                latest[required] = matching[-1]

        if len(latest) < 3:
            break

        average = sum(
            float(latest[item].get("score", 0))
            for item in level_modes
        ) / 3

        if average < 60:
            break

        unlocked = level + 1

    return unlocked


def get_level_attempt(history, role, level):
    prefix = f"Level {level}"

    attempts = [
        item for item in (history or [])
        if item.get("role") == role
        and str(item.get("mode", "")).startswith(prefix)
    ]

    return len(attempts) // 3 + 1

