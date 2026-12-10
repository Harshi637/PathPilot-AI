
# AI_engine/assessment_engine.py

import hashlib
import random
import re

from AI_engine.question_bank import (
    MCQ_BANK,
    SHORT_VARIANTS,
    INTERVIEW_VARIANTS,
)


BANK_SHARE = 0.40

LAST_AI_ERROR = ""

LEVEL_NAMES = {
    0: "Initial",
    1: "Beginner",
    2: "Intermediate",
    3: "Advanced",
}


# ==========================================================
# BASIC HELPERS
# ==========================================================

def normalize(value):
    """Normalize text for reliable skill matching."""
    return re.sub(r"[^a-z0-9]", "", str(value).lower())


def question_id(skill, question):
    """Create a stable ID for a question."""
    raw = normalize(skill) + "|" + normalize(question)
    return hashlib.sha1(raw.encode("utf-8")).hexdigest()


def _clean_seen(seen_ids):
    if not seen_ids:
        return set()

    return {
        str(item)
        for item in seen_ids
        if item is not None
    }


# ==========================================================
# SKILL MATCHING
# ==========================================================

SKILL_ALIASES = {
    "datastructures": [
        "datastructure",
        "datastructures",
        "dsa",
    ],
    "machinelearning": [
        "ml",
        "machinelearning",
    ],
    "deeplearning": [
        "dl",
        "deeplearning",
    ],
    "generativeai": [
        "ai",
        "genai",
        "generativeai",
        "generativeartificialintelligence",
    ],
    "linearalgebra": [
        "linearalgebra",
    ],
    "datavisualization": [
        "datavisualization",
        "datavisualisation",
        "visualization",
        "visualisation",
    ],
    "vector databases": [
        "vectordatabase",
        "vectordatabases",
        "vectordb",
        "faiss",
    ],
    "llm apis": [
        "llmapi",
        "llmapis",
        "llm",
        "geminiapi",
        "openaiapi",
    ],
    "htmlcss": [
        "html",
        "css",
        "htmlcss",
    ],
    "uiuxdesign": [
        "uiux",
        "ux",
        "uidesign",
        "uiuxdesign",
    ],
}


def match_skill(skill):
    """
    Match a profile/role skill to a question-bank category.
    Returns the matching bank key or None.
    """

    target = normalize(skill)

    if not target:
        return None

    bank_keys = list(MCQ_BANK.keys())

    # Exact match
    for key in bank_keys:
        if normalize(key) == target:
            return key

    # Alias match
    for key, aliases in SKILL_ALIASES.items():
        if target in [normalize(alias) for alias in aliases]:
            for bank_key in bank_keys:
                if normalize(bank_key) == normalize(key):
                    return bank_key

    # Controlled partial matching
    for key in bank_keys:
        normalized_key = normalize(key)

        if len(target) >= 5 and (
            target in normalized_key or normalized_key in target
        ):
            return key

    return None


def _select_skills(skills):
    """Return unique matching bank skill names."""

    selected = []

    for skill in skills or []:
        matched = match_skill(skill)

        if matched and matched not in selected:
            selected.append(matched)

    return selected


# ==========================================================
# QUESTION CLEANING
# ==========================================================

def _clean_mcq(item, source, level=0):
    if not isinstance(item, dict):
        return None

    question = str(item.get("question", "")).strip()
    options = item.get("options", [])
    answer = str(item.get("answer", "")).strip()

    if not question:
        return None

    if not isinstance(options, list) or len(options) != 4:
        return None

    options = [str(option).strip() for option in options]

    if any(not option for option in options):
        return None

    if answer not in options:
        return None

    skill = str(item.get("skill", "General")).strip()

    try:
        difficulty = int(item.get("difficulty", level))
    except (TypeError, ValueError):
        difficulty = level

    difficulty = max(0, min(3, difficulty))

    return {
        "id": question_id(skill, question),
        "question": question,
        "options": options,
        "answer": answer,
        "explanation": str(item.get("explanation", "")).strip(),
        "skill": skill,
        "difficulty": difficulty,
        "source": source,
    }


def _clean_written(item, source, level=0):
    if not isinstance(item, dict):
        return None

    question = str(item.get("question", "")).strip()

    if not question:
        return None

    skill = str(item.get("skill", "General")).strip()

    try:
        difficulty = int(item.get("difficulty", level))
    except (TypeError, ValueError):
        difficulty = level

    difficulty = max(0, min(3, difficulty))

    return {
        "id": question_id(skill, question),
        "question": question,
        "skill": skill,
        "difficulty": difficulty,
        "source": source,
    }


# ==========================================================
# DUPLICATE PREVENTION
# ==========================================================

def _unique_questions(items, seen_ids=None):
    seen_ids = _clean_seen(seen_ids)

    unique = []
    seen_text = set()

    for item in items:
        item_id = item.get("id")

        normalized_question = normalize(
            item.get("question", "")
        )

        if not normalized_question:
            continue

        if item_id in seen_ids:
            continue

        if normalized_question in seen_text:
            continue

        unique.append(item)
        seen_ids.add(item_id)
        seen_text.add(normalized_question)

    return unique


# ==========================================================
# QUESTION BANK SELECTION
# ==========================================================

def _bank_mcqs(skills, level):
    """
    Select questions at the requested difficulty.

    If the requested level has insufficient questions,
    use the nearest difficulty levels as a fallback.
    """

    matched_skills = _select_skills(skills)

    target_level = max(0, min(3, int(level)))

    exact = []
    fallback = []

    for skill in matched_skills:
        questions = MCQ_BANK.get(skill, [])

        for question in questions:
            difficulty = int(question.get("difficulty", 0))

            item = dict(question)
            item["skill"] = skill

            if difficulty == target_level:
                exact.append(item)
            else:
                fallback.append(item)

    # Prefer exact-level questions.
    # Use a fixed sort rather than random selection so reruns
    # do not change the bank selection unexpectedly.
    fallback.sort(
        key=lambda item: (
            abs(int(item.get("difficulty", 0)) - target_level),
            item.get("skill", ""),
            item.get("question", ""),
        )
    )

    return exact + fallback


def _bank_written(skills, level, mode):
    matched_skills = _select_skills(skills)

    variants = (
        INTERVIEW_VARIANTS
        if mode in {"interview", "mock interview", "mock_interview"}
        else SHORT_VARIANTS
    )

    selected = []

    variant_index = max(0, min(2, int(level)))

    for skill in matched_skills:
        skill_variants = variants.get(skill, [])

        if not skill_variants:
            continue

        question = skill_variants[variant_index]

        selected.append({
            "question": question,
            "skill": skill,
            "difficulty": variant_index,
        })

    return selected


# ==========================================================
# BUILD ASSESSMENT
# ==========================================================


def build_assessment_questions(
    role,
    skills,
    level=0,
    attempt=1,
    mode="mcq",
    count=10,
    seen_ids=None,
    ai_generator=None,
    previous_questions=None,
):
    """
    Builds an assessment using:
    - Up to 40% unseen question-bank questions
    - Remaining questions from AI generation
    - Additional unseen bank questions as fallback
    """

    global LAST_AI_ERROR

    LAST_AI_ERROR = ""

    requested = max(1, int(count))
    level = max(0, min(3, int(level)))

    mode_key = str(mode).lower().strip()
    seen = _clean_seen(seen_ids)

    is_mcq = mode_key in {
        "mcq",
        "multiple choice",
        "multiple-choice",
    }

    if is_mcq:
        raw_bank_items = _bank_mcqs(skills, level)
        clean_function = _clean_mcq
    else:
        raw_bank_items = _bank_written(skills, level, mode_key)
        clean_function = _clean_written

    # ======================================================
    # CLEAN BANK QUESTIONS BEFORE SELECTING THEM
    # ======================================================

    cleaned_bank_items = []

    for raw_item in raw_bank_items:

        cleaned = clean_function(
            raw_item,
            "Question Bank",
            level,
        )

        if cleaned is not None:
            cleaned_bank_items.append(cleaned)

    # Now every question has a stable ID.
    # Previously attempted questions can be filtered correctly.
    bank_items = _unique_questions(
        cleaned_bank_items,
        seen,
    )

    # ======================================================
    # SELECT INITIAL BANK QUESTIONS
    # ======================================================

    bank_target = min(
        len(bank_items),
        int(round(requested * BANK_SHARE)),
    )

    selected_bank = bank_items[:bank_target]

    combined = list(selected_bank)

    used_ids = {
        item["id"] for item in combined
    }

    used_text = {
        normalize(item["question"])
        for item in combined
    }

    # ======================================================
    # AI QUESTION GENERATION
    # ======================================================

    if len(combined) < requested and ai_generator is not None:

        for generation_attempt in range(2):

            remaining = requested - len(combined)

            if remaining <= 0:
                break

            try:
                raw_questions = ai_generator(
                    role=role,
                    skills=skills,
                    level=level,
                    mode=mode,
                    count=remaining,
                    seen_questions=list(
                        previous_questions or []
                    ),
                )

                if not isinstance(raw_questions, list):
                    continue

                for raw_item in raw_questions:

                    if len(combined) >= requested:
                        break

                    if is_mcq:
                        cleaned = _clean_mcq(
                            raw_item,
                            "AI Generated",
                            level,
                        )
                    else:
                        cleaned = _clean_written(
                            raw_item,
                            "AI Generated",
                            level,
                        )

                    if cleaned is None:
                        continue

                    item_id = cleaned["id"]

                    normalized_question = normalize(
                        cleaned["question"]
                    )

                    if item_id in seen:
                        continue

                    if item_id in used_ids:
                        continue

                    if normalized_question in used_text:
                        continue

                    combined.append(cleaned)

                    used_ids.add(item_id)
                    used_text.add(normalized_question)

                if len(combined) >= requested:
                    break

            except Exception as error:

                LAST_AI_ERROR = str(error)

                # Do not repeatedly call Gemini after an API error.
                break

    # ======================================================
    # QUESTION BANK FALLBACK
    # ======================================================

    # All bank questions have already been cleaned and
    # filtered. Continue from the remaining eligible pool.
    if len(combined) < requested:

        for item in bank_items[bank_target:]:

            if len(combined) >= requested:
                break

            if item["id"] in used_ids:
                continue

            normalized_question = normalize(
                item["question"]
            )

            if normalized_question in used_text:
                continue

            fallback_item = dict(item)
            fallback_item["source"] = "Question Bank"

            combined.append(fallback_item)

            used_ids.add(fallback_item["id"])
            used_text.add(normalized_question)

    return combined[:requested]


# ==========================================================
# PUBLIC FUNCTIONS USED BY APP.PY
# ==========================================================

def get_assessment_questions(
    role,
    skills,
    level=0,
    attempt=1,
    mode="mcq",
    count=10,
    seen_ids=None,
    ai_generator=None,
    previous_questions=None,
):
    return build_assessment_questions(
        role=role,
        skills=skills,
        level=level,
        attempt=attempt,
        mode=mode,
        count=count,
        seen_ids=seen_ids,
        ai_generator=ai_generator,
        previous_questions=previous_questions,
    )


def get_initial_written_questions(
    role,
    skills,
    mode="short",
    count=5,
    seen_ids=None,
    ai_generator=None,
    previous_questions=None,
):
    return build_assessment_questions(
        role=role,
        skills=skills,
        level=0,
        attempt=1,
        mode=mode,
        count=count,
        seen_ids=seen_ids,
        ai_generator=ai_generator,
        previous_questions=previous_questions,
    )


def get_last_ai_error():
    return LAST_AI_ERROR


# ==========================================================
# INDEPENDENT ASSESSMENT PROGRESSION
# ==========================================================

def _track_name(mode):
    mode = str(mode).lower().strip()

    if mode in {"mcq", "multiple choice", "multiple-choice"}:
        return "MCQ"

    if mode in {"interview", "mock interview", "mock_interview"}:
        return "Mock Interview"

    return "Short Answer"


def _get_attempt_mode(attempt):
    return str(
        attempt.get(
            "question_mode",
            attempt.get("mode", ""),
        )
    ).lower().strip()


def _get_attempt_role(attempt):
    return str(
        attempt.get(
            "target_role",
            attempt.get(
                "role",
                "",
            ),
        )
    ).strip()


def _get_attempt_score(attempt):
    value = attempt.get(
        "score",
        attempt.get(
            "percentage",
            attempt.get("accuracy", 0),
        ),
    )

    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0


def _get_attempt_level(attempt):
    value = attempt.get("level", 0)

    try:
        return int(value)
    except (TypeError, ValueError):
        return 0


def _mode_matches(attempt, mode):
    track = _track_name(mode)
    stored_mode = _get_attempt_mode(attempt)

    if track == "MCQ":
        return "mcq" in stored_mode

    if track == "Mock Interview":
        return "interview" in stored_mode

    return (
        "short" in stored_mode
        or "answer" in stored_mode
    )


def get_level(history, mode, role):
    """
    Returns the next unlocked level for a specific role
    and assessment type.

    Each assessment track progresses independently.
    A score of at least 60% unlocks the next level.
    """

    history = history or []

    matching_attempts = []

    for attempt in history:

        if not isinstance(attempt, dict):
            continue

        attempt_role = _get_attempt_role(attempt)

        if attempt_role and attempt_role != str(role).strip():
            continue

        if _mode_matches(attempt, mode):
            matching_attempts.append(attempt)

    # Initial assessment must be passed first.
    initial_attempts = [
        item
        for item in matching_attempts
        if _get_attempt_level(item) == 0
    ]

    if not initial_attempts:
        return 0

    if max(
        _get_attempt_score(item)
        for item in initial_attempts
    ) < 60:
        return 0

    unlocked_level = 1

    while unlocked_level <= 3:

        level_attempts = [
            item
            for item in matching_attempts
            if _get_attempt_level(item) == unlocked_level
        ]

        if not level_attempts:
            return unlocked_level

        best_score = max(
            _get_attempt_score(item)
            for item in level_attempts
        )

        if best_score < 60:
            return unlocked_level

        unlocked_level += 1

    return 3


def get_level_attempt(history, role, level, mode=None):
    """
    Returns the next attempt number for the specified
    role, level, and assessment type.
    """

    history = history or []

    matching_count = 0

    for attempt in history:

        if not isinstance(attempt, dict):
            continue

        attempt_role = _get_attempt_role(attempt)

        if attempt_role and attempt_role != str(role).strip():
            continue

        if _get_attempt_level(attempt) != int(level):
            continue

        if mode is not None and not _mode_matches(attempt, mode):
            continue

        matching_count += 1

    return matching_count + 1
