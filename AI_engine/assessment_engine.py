# AI_engine/assessment_engine.py
"""Question selection, AI question validation, and independent progression tracks."""

import hashlib
import re

from AI_engine.question_bank import (
    MCQ_BANK,
    SHORT_VARIANTS,
    INTERVIEW_VARIANTS,
)

LEVEL_NAMES = {
    0: "Initial Assessment",
    1: "Level 1 - Beginner",
    2: "Level 2 - Intermediate",
    3: "Level 3 - Advanced",
}

# Keep the curated-bank share modest so assessments can introduce new questions.
BANK_SHARE = 0.4
LAST_AI_ERROR = ""


def get_last_ai_error():
    return LAST_AI_ERROR


def normalize(value):
    return re.sub(r"[^a-z0-9]", "", str(value).lower())


def question_id(question):
    """Stable ID based on the normalized question text."""
    text = normalize(question.get("question", ""))
    skill = normalize(question.get("skill", ""))
    digest = hashlib.sha1(f"{skill}:{text}".encode("utf-8")).hexdigest()[:12]
    return f"{skill}_{digest}"


def match_skill(skill, bank):
    target = normalize(skill)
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
        if target and (target in item_normalized or item_normalized in target):
            return item
    return None


def _select_skills(skills, bank):
    selected = []
    for skill in skills or []:
        matched = match_skill(skill, bank)
        if matched and matched not in selected:
            selected.append(matched)
    return selected


def _as_question_list(value):
    if isinstance(value, str):
        return [value] if value.strip() else []
    if isinstance(value, (list, tuple)):
        return [str(item).strip() for item in value if str(item).strip()]
    return []


def _clean_seen(seen_ids):
    return {str(item) for item in (seen_ids or []) if item}


def _clean_mcq(item, skill, level, source):
    if not isinstance(item, dict):
        return None
    question = str(item.get("question", "")).strip()
    options = item.get("options")
    answer = str(item.get("answer", "")).strip()
    if not question or not isinstance(options, list) or len(options) < 2 or not answer:
        return None
    options = [str(option).strip() for option in options if str(option).strip()]
    if len(options) < 2 or answer not in options:
        return None
    result = dict(item)
    result.update({
        "question": question,
        "options": options,
        "answer": answer,
        "explanation": str(item.get("explanation", "")).strip(),
        "skill": str(item.get("skill") or skill),
        "difficulty": max(0, min(3, int(item.get("difficulty", level or 1)))),
        "source": source,
    })
    result["id"] = str(item.get("id") or question_id(result))
    return result


def _clean_written(item, skill, level, source):
    if isinstance(item, str):
        item = {"question": item}
    if not isinstance(item, dict):
        return None
    question = str(item.get("question", "")).strip()
    if not question:
        return None
    result = dict(item)
    result.update({
        "question": question,
        "skill": str(item.get("skill") or skill),
        "difficulty": max(0, min(3, int(item.get("difficulty", level or 1)))),
        "source": source,
    })
    result["id"] = str(item.get("id") or question_id(result))
    return result


def _unique_questions(items, seen_ids):
    output = []
    seen = set(seen_ids)
    seen_text = set()
    for item in items:
        if not item:
            continue
        qid = str(item.get("id") or question_id(item))
        text_key = normalize(item.get("question", ""))
        if not text_key or qid in seen or text_key in seen_text:
            continue
        item["id"] = qid
        seen.add(qid)
        seen_text.add(text_key)
        output.append(item)
    return output


def _bank_mcqs(skills, level):
    selected_skills = _select_skills(skills, MCQ_BANK)
    questions = []
    for skill in selected_skills:
        for item in MCQ_BANK.get(skill, []):
            question = _clean_mcq(item, skill, level, "Question Bank")
            if question:
                questions.append(question)
    return questions


def _bank_written(skills, mode, level):
    bank = INTERVIEW_VARIANTS if "interview" in str(mode).lower() else SHORT_VARIANTS
    questions = []
    for skill in _select_skills(skills, bank):
        variants = _as_question_list(bank.get(skill))
        # Initial level uses the original curated question; higher levels use
        # the bank's practical/challenge variants, if not already attempted.
        index = min(max(0, int(level)), max(0, len(variants) - 1))
        if variants:
            question = _clean_written(variants[index], skill, level, "Question Bank")
            if question:
                questions.append(question)
    return questions


def build_assessment_questions(
    role,
    skills,
    level=0,
    mode="mcq",
    count=10,
    seen_ids=None,
    ai_generator=None,
):
    """Build a mixed assessment and make one top-up request if AI under-delivers."""
    global LAST_AI_ERROR
    LAST_AI_ERROR = ""
    requested = max(1, int(count))
    level = max(0, min(3, int(level)))
    mode_key = str(mode).lower()
    seen = _clean_seen(seen_ids)

    is_mcq = mode_key in {"mcq", "multiple choice", "multiple-choice"}
    bank_items = _bank_mcqs(skills, level) if is_mcq else _bank_written(skills, mode_key, level)
    bank_items = _unique_questions(bank_items, seen)

    bank_target = min(len(bank_items), int(round(requested * BANK_SHARE)))
    selected_bank = bank_items[:bank_target]
    combined = list(selected_bank)
    ai_target = requested - len(combined)

    # Generate the missing questions. If Gemini returns fewer than requested,
    # make one bounded top-up request for the remainder, excluding what it gave us.
    if ai_generator and ai_target > 0:
        for _ in range(2):
            missing = requested - len(combined)
            if missing <= 0:
                break
            excluded_text = [item.get("question", "") for item in combined]
            try:
                raw = ai_generator(
                    role=role,
                    skills=list(skills or []),
                    level=level,
                    mode="mcq" if is_mcq else mode_key,
                    count=missing,
                    seen_questions=excluded_text + [
                        item.get("question", "") for item in bank_items
                    ],
                )
            except Exception as error:
                # Gemini outages (including 503 UNAVAILABLE) must not discard
                # usable curated questions. Continue with the bank fallback.
                LAST_AI_ERROR = str(error)
                break

            generated = []
            if isinstance(raw, list):
                for item in raw:
                    generated_skill = item.get("skill", "General") if isinstance(item, dict) else "General"
                    try:
                        cleaned = (
                            _clean_mcq(item, generated_skill, level, "AI Generated")
                            if is_mcq
                            else _clean_written(item, generated_skill, level, "AI Generated")
                        )
                    except (TypeError, ValueError):
                        cleaned = None
                    if cleaned:
                        generated.append(cleaned)

            generated = _unique_questions(
                generated,
                seen | {str(item.get("id")) for item in combined},
            )
            combined.extend(generated[:missing])

    # Fill remaining slots from every other unused curated-bank question.
    # This also provides a working assessment when Gemini is temporarily down.
    if len(combined) < requested:
        remaining = _unique_questions(
            bank_items,
            seen | {str(item.get("id")) for item in combined},
        )
        combined.extend(remaining[: requested - len(combined)])

    return combined[:requested]


def get_assessment_questions(
    role,
    skills,
    level=0,
    attempt=1,
    mode="mcq",
    count=10,
    seen_ids=None,
    ai_generator=None,
):
    """Backward-compatible MCQ/written assessment entry point."""
    return build_assessment_questions(
        role=role,
        skills=skills,
        level=level,
        mode=mode,
        count=count,
        seen_ids=seen_ids,
        ai_generator=ai_generator,
    )


def get_initial_written_questions(
    role,
    skills,
    mode="short",
    attempt=1,
    level=0,
    count=5,
    seen_ids=None,
    ai_generator=None,
):
    return build_assessment_questions(
        role=role,
        skills=skills,
        level=level,
        mode=mode,
        count=count,
        seen_ids=seen_ids,
        ai_generator=ai_generator,
    )


# ==================================================
# INDEPENDENT ASSESSMENT TRACKS
# ==================================================


def _track_name(mode):
    value = str(mode).strip().lower()
    if "interview" in value:
        return "Mock Interview"
    if "short" in value:
        return "Short Answer"
    return "MCQ"


def _score(item):
    try:
        return float(item.get("score", 0))
    except (TypeError, ValueError, AttributeError):
        return 0.0


def _latest_attempt(history, role, expected_mode):
    matches = [
        item for item in (history or [])
        if item.get("role") == role and item.get("mode") == expected_mode
    ]
    return matches[-1] if matches else None


def get_level(history, mode, role):
    """Highest unlocked level for this assessment type and role only."""
    track = _track_name(mode)
    initial = _latest_attempt(history, role, track)
    if initial is None or _score(initial) < 60:
        return 0

    unlocked = 1
    for completed_level in range(1, 4):
        expected_mode = f"Level {completed_level} {track}"
        latest = _latest_attempt(history, role, expected_mode)
        if latest is None or _score(latest) < 60:
            break
        unlocked = completed_level + 1
    return min(unlocked, 3)


def get_level_attempt(history, role, level, mode=None):
    """Next attempt number for a given track and level."""
    level = int(level)
    if mode is None:
        if level == 0:
            expected_modes = {"MCQ", "Short Answer", "Mock Interview"}
        else:
            prefix = f"Level {level} "
            return 1 + sum(
                1 for item in (history or [])
                if item.get("role") == role
                and str(item.get("mode", "")).startswith(prefix)
            )
    else:
        track = _track_name(mode)
        expected_modes = {track if level == 0 else f"Level {level} {track}"}

    completed = sum(
        1 for item in (history or [])
        if item.get("role") == role and item.get("mode") in expected_modes
    )
    return completed + 1
