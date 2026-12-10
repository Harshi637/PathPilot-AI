
import json
import os
from datetime import datetime

import streamlit as st

try:
    from google import genai
except ImportError:
    genai = None

from database.db import (
    init_db,
    save_profile,
    save_assessment,
    get_assessments,
    get_latest_profile,
    get_seen_question_ids,
)

from AI_engine.career_data import (
    get_domains,
    get_roles,
    get_role_details,
    get_all_skills,
)

from AI_engine.assessment_engine import (
    get_assessment_questions,
    get_initial_written_questions,
    get_level,
    get_level_attempt,
    LEVEL_NAMES,
    get_last_ai_error,
)


# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="PathPilot AI",
    page_icon="🧭",
    layout="wide",
)


# ==================================================
# PATHPILOT AI - GLOBAL UI THEME
# ==================================================


# ==================================================
# PATHPILOT AI - FORM INPUT VISIBILITY FIX
# ==================================================

st.markdown("""
<style>

/* Text areas */
.stTextArea textarea,
[data-baseweb="textarea"] textarea {
    background-color: #FFFFFF !important;
    color: #1E293B !important;
    -webkit-text-fill-color: #1E293B !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 10px !important;
    caret-color: #2563EB !important;
}

/* Text inputs */
.stTextInput input,
[data-baseweb="input"] input,
.stNumberInput input,
.stDateInput input,
.stTimeInput input {
    background-color: #FFFFFF !important;
    color: #1E293B !important;
    -webkit-text-fill-color: #1E293B !important;
    border: 1px solid #CBD5E1 !important;
    caret-color: #2563EB !important;
}

/* Placeholder text */
.stTextArea textarea::placeholder,
.stTextInput input::placeholder,
[data-baseweb="textarea"] textarea::placeholder,
[data-baseweb="input"] input::placeholder {
    color: #94A3B8 !important;
    -webkit-text-fill-color: #94A3B8 !important;
    opacity: 1 !important;
}

/* Select boxes */
[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    color: #1E293B !important;
    border-color: #CBD5E1 !important;
}

[data-baseweb="select"] input {
    color: #1E293B !important;
    -webkit-text-fill-color: #1E293B !important;
}

/* Form labels */
.stTextArea label,
.stTextInput label,
.stSelectbox label,
.stNumberInput label,
.stSlider label,
.stMultiSelect label {
    color: #334155 !important;
    font-weight: 600 !important;
}

/* Text inside form fields */
.stTextArea,
.stTextInput,
.stNumberInput {
    color: #1E293B !important;
}

/* Focus state */
.stTextArea textarea:focus,
.stTextInput input:focus {
    border-color: #2563EB !important;
    box-shadow: 0 0 0 2px rgba(37, 99, 235, 0.12) !important;
}

/* Alerts */
[data-testid="stAlert"] {
    background-color: #EFF6FF !important;
    border: 1px solid #BFDBFE !important;
    border-radius: 12px !important;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] span,
[data-testid="stAlert"] [data-testid="stMarkdownContainer"] * {
    color: #1E3A8A !important;
}

</style>
""", unsafe_allow_html=True)


init_db()

st.markdown("""
<div style="background:linear-gradient(120deg,#172554,#2563EB);padding:30px 34px;border-radius:18px;margin-bottom:25px;">
<div style="color:#BFDBFE;font-size:13px;font-weight:700;letter-spacing:2px;text-transform:uppercase;">YOUR CAREER COMPANION</div>
<div style="color:white;font-size:36px;font-weight:800;margin-top:12px;line-height:1.3;">🧭 PathPilot AI</div>
<div style="color:#DBEAFE;font-size:16px;margin-top:8px;">Discover your path. Bridge your gaps. Build your future.</div>
</div>
""", unsafe_allow_html=True)

# ==================================================
# 2. DYNAMIC CAREER DATABASE
# ==================================================

ALL_DOMAINS = get_domains()
ALL_ROLES = get_roles()
ALL_SKILLS = get_all_skills()

CAREER_REQUIREMENTS = {}

for career_role in ALL_ROLES:
    details = get_role_details(career_role) or {}
    CAREER_REQUIREMENTS[career_role] = {
        skill: 3 for skill in details.get("skills", [])
    }


# ==================================================
# 3. CAREER FUNCTIONS
# ==================================================

def get_recommended_role(profile):

    role = profile.get("target_role")

    if role in CAREER_REQUIREMENTS:
        return role

    recommendations = recommend_careers(profile)

    return recommendations[0]["role"] if recommendations else None


def recommend_careers(profile):

    current_skills = profile.get("current_skills", {}) or {}
    interests = profile.get("interests", []) or []
    target_domain = profile.get("target_domain", "")

    recommendations = []

    for role_name in ALL_ROLES:

        details = get_role_details(role_name) or {}
        required_skills = CAREER_REQUIREMENTS.get(role_name, {})
        total = len(required_skills)

        matched = sum(
            1 for skill in required_skills if skill in current_skills
        )

        skill_score = matched / total * 65 if total else 0
        domain = details.get("domain", "")

        domain_score = 35 if (
            domain in interests or domain == target_domain
        ) else 0

        recommendations.append({
            "role": role_name,
            "domain": domain,
            "score": round(skill_score + domain_score, 1),
            "matched": matched,
            "total": total,
        })

    return sorted(
        recommendations,
        key=lambda item: item["score"],
        reverse=True,
    )


# ==================================================
# 4. SKILL GAP ANALYSIS
# ==================================================

def calculate_skill_gaps(profile):

    role_name = profile.get("target_role")

    if role_name not in CAREER_REQUIREMENTS:
        role_name = get_recommended_role(profile)

    if not role_name:
        return []

    current_skills = profile.get("current_skills", {}) or {}
    weak_skills = profile.get("assessment_weak_skills", []) or []

    results = []

    for skill, required in CAREER_REQUIREMENTS[role_name].items():

        current = current_skills.get(skill)
        assessment_weak = skill in weak_skills
        gap = None
        assessment_note = ""

        if current is None:

            if assessment_weak:
                status = "Needs practice"
                assessment_note = (
                    "Your assessment identified this skill as an area "
                    "that needs improvement."
                )
            else:
                status = "Not reported"

        elif current < required:

            gap = required - current

            if assessment_weak:
                status = "Needs practice"
                assessment_note = (
                    "Your reported proficiency and assessment results "
                    "both indicate that this skill needs improvement."
                )
            else:
                status = "Skill gap"

        else:

            gap = 0

            if assessment_weak:
                status = "Assessment mismatch"
                assessment_note = (
                    "Your reported proficiency meets the requirement, "
                    "but your assessment indicates a weakness. "
                    "Consider retaking the assessment."
                )
            else:
                status = "Requirement met"

        results.append({
            "skill": skill,
            "current": current,
            "required": required,
            "gap": gap,
            "status": status,
            "assessment_note": assessment_note,
        })

    priority = {
        "Needs practice": 0,
        "Skill gap": 1,
        "Assessment mismatch": 2,
        "Not reported": 3,
        "Requirement met": 4,
    }

    return sorted(
        results,
        key=lambda item: (
            priority[item["status"]],
            -(item["gap"] or 0),
        ),
    )


# ==================================================
# 5. PERSONALIZED LEARNING ROADMAP
# ==================================================

def generate_learning_roadmap(profile):

    role_name = get_recommended_role(profile)

    if not role_name:
        return [], None

    gaps = calculate_skill_gaps({
        **profile,
        "target_role": role_name,
    })

    skills = [
        item["skill"]
        for item in gaps
        if item["status"] != "Requirement met"
    ]

    if not skills:
        skills = list(CAREER_REQUIREMENTS.get(role_name, {}).keys())

    if not skills:
        return [], role_name

    details = get_role_details(role_name) or {}
    projects = details.get("projects", []) or []

    weeks = int(profile.get("target_timeline_weeks", 12))
    hours = int(profile.get("learning_hours_per_week", 10))

    activities = [
        "Learn fundamentals and understand core concepts.",
        "Solve exercises and practise important concepts.",
        "Build practical exercises or a mini project.",
        "Revise concepts and test your understanding.",
    ]

    roadmap = []

    for week in range(1, weeks + 1):

        skill = skills[(week - 1) % len(skills)]
        cycle = (week - 1) // len(skills)
        activity = activities[min(cycle, 3)]
        project = None

        if week == weeks and projects:
            activity = (
                "Complete your final project and revise key concepts."
            )
            project = projects[0]

        roadmap.append({
            "week": week,
            "skill": skill,
            "hours": hours,
            "activity": activity,
            "project": project,
        })

    return roadmap, role_name


# ==================================================
# 6. GEMINI WRITTEN-ANSWER EVALUATION
# ==================================================

def get_gemini_api_key():

    try:
        key = st.secrets.get("GEMINI_API_KEY", "")
    except Exception:
        key = ""

    return key or os.getenv("GEMINI_API_KEY", "")


def evaluate_written_answers(mode, role_name, questions, answers):

    api_key = get_gemini_api_key()

    if not api_key:
        raise ValueError(
            "Gemini API key not found. Add GEMINI_API_KEY "
            "to .streamlit/secrets.toml."
        )

    if genai is None:
        raise ImportError(
            "Google GenAI SDK is missing. Run: pip install google-genai"
        )

    answer_items = [
        {"question": question, "answer": answers[index]}
        for index, question in enumerate(questions)
    ]

    prompt = f"""
You are an experienced technical interviewer and career assessor.

Assessment type: {mode}
Target role: {role_name}

Evaluate each answer fairly and constructively.
- Give each answer a score from 0 to 10.
- Give concise, specific feedback.
- Identify strengths and improvements.
- Accept technically correct alternative explanations.
- Do not assume experience the candidate did not mention.
- Give an appropriate low score to empty or irrelevant answers.

Return ONLY valid JSON in this exact structure:
{{
  "evaluations": [
    {{
      "score": 0,
      "feedback": "Specific feedback",
      "strengths": ["Strength"],
      "improvements": ["Improvement"]
    }}
  ],
  "overall_feedback": "Summary of performance",
  "weak_areas": ["Skill or topic to improve"],
  "recommendations": ["Actionable next step"]
}}

Return exactly {len(questions)} evaluation objects in question order.

Candidate responses:
{json.dumps(answer_items, ensure_ascii=False)}
"""

    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={"response_mime_type": "application/json"},
    )

    result = json.loads(response.text)
    evaluations = result.get("evaluations", [])

    if len(evaluations) != len(questions):
        raise ValueError(
            "The AI returned an unexpected number of evaluations. "
            "Please submit again."
        )

    for evaluation in evaluations:
        evaluation["score"] = max(
            0,
            min(10, float(evaluation.get("score", 0))),
        )

    result["average_score"] = round(
        sum(item["score"] for item in evaluations) / len(evaluations),
        1,
    )

    return result


# ==================================================
# 7. ASSESSMENT / PROGRESS HELPERS
# ==================================================

def save_attempt(mode, role_name, score, weak_skills, questions=None, level=0, question_mode=None):

    profile = st.session_state.get("student_profile") or {}
    student_id = profile.get("student_id")

    if not student_id:
        latest_profile = get_latest_profile() or {}
        student_id = latest_profile.get("student_id")

    if not student_id:
        st.error("Student profile ID is missing. Please save your profile again.")
        return

    attempt = {
        "date": datetime.now().strftime("%d-%m-%Y %H:%M"),
        "mode": mode,
        "question_mode": question_mode or mode,
        "role": role_name,
        "score": score,
        "weak_skills": weak_skills or [],
    }

    profile["student_id"] = student_id
    profile["assessment_weak_skills"] = sorted(set(weak_skills or []))
    saved_id = save_profile(profile)
    profile["student_id"] = saved_id

    # Store both the assessment result and the exact questions attempted.
    save_assessment(saved_id, attempt, questions=questions or [], level=level)
    st.session_state["student_profile"] = profile

    if int(level) > 0:
        track_key = question_mode or mode
        if "interview" in str(track_key).lower():
            track_key = "interview"
        elif "short" in str(track_key).lower():
            track_key = "short"
        else:
            track_key = "mcq"
        st.session_state[f"active_level_{role_name}_{track_key}"] = None


def display_written_result(result):

    st.subheader("Assessment Feedback")

    col1, col2 = st.columns(2)

    col1.metric(
        "Average Score",
        f"{result['average_score']}/10",
    )

    col2.metric(
        "Questions Evaluated",
        len(result["evaluations"]),
    )

    st.progress(min(result["average_score"] / 10, 1.0))

    st.write("### Overall Feedback")
    st.write(result.get("overall_feedback", ""))

    for index, evaluation in enumerate(
        result["evaluations"], start=1
    ):

        with st.expander(
            f"Answer {index} — {evaluation['score']}/10",
            expanded=True,
        ):

            st.write("**Feedback**")
            st.write(evaluation.get("feedback", ""))

            st.write("**Strengths**")

            for item in evaluation.get("strengths", []):
                st.write(f"- {item}")

            st.write("**Areas to improve**")

            for item in evaluation.get("improvements", []):
                st.write(f"- {item}")

    st.write("### Weak Areas")

    weak_areas = result.get("weak_areas", [])

    if weak_areas:
        for item in weak_areas:
            st.warning(item)
    else:
        st.success("No major weak areas were identified.")

    st.write("### Recommended Next Steps")

    for item in result.get("recommendations", []):
        st.write(f"- {item}")


def get_role_skills(role_name):
    return list(CAREER_REQUIREMENTS.get(role_name, {}).keys())


@st.cache_data(show_spinner=False, ttl=3600)
def generate_assessment_questions_cached(role, skills, level, mode, count, seen_questions):
    """One Gemini request per unique assessment specification; cached across reruns."""
    api_key = get_gemini_api_key()
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is missing. Check .streamlit/secrets.toml.")
    if genai is None:
        raise RuntimeError("The google-genai package is not installed in this environment.")

    difficulty = {
        0: "fundamental concepts and beginner understanding",
        1: "basic application and practical understanding",
        2: "intermediate problem-solving and realistic scenarios",
        3: "advanced debugging, design decisions, and complex real-world scenarios",
    }.get(int(level), "role-relevant technical concepts")

    if mode == "mcq":
        format_instructions = "Return a JSON array. Every item must have: question, options (exactly four strings), answer (must exactly match one option), explanation, skill, difficulty (integer 0-3)."
    else:
        format_instructions = "Return a JSON array. Every item must have: question, skill, difficulty (integer 0-3). Questions must be open-ended and suitable for a written response."

    prompt = f"""You are creating original assessment questions for a career-learning platform.
Target role: {role}
Relevant skills: {', '.join(skills)}
Assessment type: {mode}
Level: {level} ({difficulty})
Generate exactly {count} NEW, distinct questions. Keep every question tightly relevant to the target role and listed skills.
Do not repeat or lightly rephrase any question in the exclusion list.
For higher levels, increase reasoning and practical complexity; do not merely use longer wording.
{format_instructions}
Excluded previous questions:
{json.dumps(list(seen_questions), ensure_ascii=False)}
Return only valid JSON. No markdown fences or extra text."""

    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={"response_mime_type": "application/json"},
    )
    raw = json.loads(response.text)
    if isinstance(raw, dict):
        raw = raw.get("questions", [])
    return raw if isinstance(raw, list) else []


def get_cached_initial_written_questions(role_name, skills, mode):
    cache_key = f"initial_questions_{mode}_{role_name}"
    if cache_key not in st.session_state:
        st.session_state[cache_key] = assessment_questions_for(
            role_name, skills, 0, 1, mode, 5
        )
    return st.session_state[cache_key]


def get_attempt_history(profile):
    student_id = profile.get("student_id")
    if not student_id:
        return []
    return get_assessments(student_id) or []


def get_latest_track_attempt(history, role_name, mode_name):
    matches = [
        item for item in (history or [])
        if item.get("role") == role_name and item.get("mode") == mode_name
    ]
    return matches[-1] if matches else None


def show_completed_track(history, role_name, mode_name):
    """Show saved result instead of trying to load already-used questions."""
    attempt = get_latest_track_attempt(history, role_name, mode_name)
    if not attempt:
        return False
    st.success(f"{mode_name} initial assessment completed.")
    c1, c2 = st.columns(2)
    c1.metric("Last Score", f"{attempt.get('score', 0):g}%")
    c2.metric("Attempt Date", attempt.get("date", "—"))
    weak = attempt.get("weak_skills", []) or []
    if weak:
        st.write("**Skills to improve:** " + ", ".join(weak))
    else:
        st.write("No weak skills recorded for this attempt.")
    st.caption("Your completed assessment is saved. You do not need to retake it here.")
    return True


# ==================================================
# 8. QUESTION FETCHING
# ==================================================

def assessment_questions_for(role_name, skills, level, attempt, mode, count):
    try:
        profile = st.session_state.get("student_profile") or {}
        student_id = profile.get("student_id")
        seen_ids = get_seen_question_ids(student_id, role_name, mode) if student_id else set()
        seen_history = []
        if student_id:
            # Question text is passed to Gemini so it can avoid semantic repeats.
            from database.db import get_question_history
            seen_history = [row.get("question_text", "") for row in get_question_history(student_id, role_name, mode)]

        def ai_generator(**kwargs):
            return generate_assessment_questions_cached(
                kwargs.get("role", role_name),
                tuple(kwargs.get("skills", skills)),
                int(kwargs.get("level", level)),
                kwargs.get("mode", mode),
                int(kwargs.get("count", count)),
                tuple(seen_history + list(kwargs.get("seen_questions", []))),
            )

        questions = get_assessment_questions(
            role=role_name,
            skills=skills,
            level=level,
            attempt=attempt,
            mode=mode,
            count=count,
            seen_ids=seen_ids,
            ai_generator=ai_generator,
        )
        return questions or []
    except Exception as error:
        st.error(f"Could not load {mode} questions: {error}")
        return []


# ==================================================
# 9. MCQ ASSESSMENT RENDERING
# ==================================================

def render_mcq_assessment(
    role_name, skills, level, attempt, mode_label
):

    questions = assessment_questions_for(
        role_name,
        skills,
        level,
        attempt,
        "mcq",
        10,
    )
    ai_error = get_last_ai_error()
    if ai_error:
        st.warning(f"Gemini is temporarily unavailable. Using unused question-bank questions where possible. Details: {ai_error}")

    if not questions:
        st.warning(
            "No unused MCQ questions are available for this role right now. "
            "Gemini may be temporarily unavailable, and the curated question "
            "bank has no matching unused questions."
        )
        if st.button("Retry question generation", key=f"retry_mcq_{role_name}_{level}_{attempt}"):
            st.rerun()
        return

    bank_count = sum(1 for item in questions if item.get("source") == "Question Bank")
    ai_count = sum(1 for item in questions if item.get("source") == "AI Generated")
    if len(questions) < 10:
        st.warning(
            f"Only {len(questions)} of the intended 10 questions are available. "
            "This can happen when Gemini is unavailable and the unused question "
            "bank is limited. You can still complete this assessment."
        )
    if ai_count == 0:
        st.info(
            f"Gemini is temporarily unavailable or returned no valid questions. "
            f"Using {bank_count} unused curated question(s) instead."
        )
    st.caption(
        f"{len(questions)} role-relevant MCQs | "
        f"{LEVEL_NAMES.get(level, f'Level {level}')} | "
        f"{ai_count} AI-generated + {bank_count} question-bank"
    )

    form_key = f"mcq_form_{role_name}_{level}_{attempt}"
    result_key = f"result_{mode_label}_{role_name}_{level}_{attempt}"

    with st.form(form_key):

        selected_answers = []

        for number, question in enumerate(questions, start=1):

            st.markdown(
                f"**Q{number}. {question['question']}**"
            )

            st.caption(
                f"Skill: {question.get('skill', 'General')} | "
                f"Difficulty: {question.get('difficulty', level + 1)} | "
                f"Source: {question.get('source', 'Question Bank')}"
            )

            options = question.get("options", [])

            if not options:
                st.error(f"Question {number} has no answer options.")
                return

            answer = st.radio(
                "Choose your answer",
                options,
                index=None,
                key=(
                    f"answer_{mode_label}_{role_name}_"
                    f"{level}_{attempt}_{number}"
                ),
            )

            selected_answers.append(answer)
            st.divider()

        submitted = st.form_submit_button(
            "Submit MCQ Assessment",
            type="primary",
            use_container_width=True,
        )

    if submitted:

        if any(answer is None for answer in selected_answers):
            st.warning("Please answer all questions before submitting.")

        else:

            correct = 0
            skill_results = {}

            for question, selected in zip(
                questions, selected_answers
            ):

                skill = question.get("skill", "General")

                skill_results.setdefault(
                    skill,
                    {"correct": 0, "total": 0},
                )

                skill_results[skill]["total"] += 1

                if selected == question.get("answer"):
                    correct += 1
                    skill_results[skill]["correct"] += 1

            total = len(questions)

            if total == 0:
                st.error("No questions available to score.")
                return

            score = round(correct / total * 100)

            weak_skills = [
                skill
                for skill, data in skill_results.items()
                if data["correct"] / data["total"] < 0.6
            ]

            result = {
                "correct": correct,
                "total": total,
                "score": score,
                "weak_skills": weak_skills,
                "skill_results": skill_results,
                "questions": questions,
                "answers": selected_answers,
            }

            save_attempt(
                mode_label,
                role_name,
                score,
                weak_skills,
                questions=questions,
                level=level,
                question_mode="mcq",
            )

            st.session_state[result_key] = result
            st.rerun()

    if result_key in st.session_state:

        result = st.session_state[result_key]

        st.divider()
        st.subheader("MCQ Result")

        c1, c2, c3 = st.columns(3)

        c1.metric("Score", f"{result['score']}%")
        c2.metric(
            "Correct",
            f"{result['correct']}/{result['total']}",
        )
        c3.metric(
            "Incorrect",
            result["total"] - result["correct"],
        )

        st.progress(result["score"] / 100)

        st.write("### Skill-wise Performance")

        for skill, data in result["skill_results"].items():

            percent = round(
                data["correct"] / data["total"] * 100
            )

            st.write(
                f"**{skill}:** {data['correct']}/{data['total']} "
                f"({percent}%)"
            )

        if result["weak_skills"]:

            st.write("### Skills to Improve")

            for skill in result["weak_skills"]:
                st.warning(skill)

        st.write("### Answer Review")

        for number, (question, selected) in enumerate(
            zip(result["questions"], result["answers"]),
            start=1,
        ):

            st.markdown(
                f"**Q{number}. {question['question']}**"
            )

            st.write(f"Your answer: {selected}")

            st.write(
                f"Correct answer: {question.get('answer', '')}"
            )

            st.caption(question.get("explanation", ""))

            if selected == question.get("answer"):
                st.success("Correct")
            else:
                st.error("Incorrect")


# ==================================================
# 10. WRITTEN ASSESSMENT RENDERING
# ==================================================

def render_written_assessment(
    role_name,
    skills,
    level,
    attempt,
    mode,
    mode_label,
):

    questions_data = assessment_questions_for(
        role_name,
        skills,
        level,
        attempt,
        mode,
        5,
    )
    ai_error = get_last_ai_error()
    if ai_error:
        st.warning(f"Gemini is temporarily unavailable. Using unused question-bank questions where possible. Details: {ai_error}")

    if not questions_data:
        st.warning(
            "No unused written questions are available for this role right now. "
            "Gemini may be temporarily unavailable, and no matching bank questions "
            "were found."
        )
        if st.button(
            "Retry question generation",
            key=f"retry_written_{mode_label}_{role_name}_{level}_{attempt}",
        ):
            st.rerun()
        return

    bank_count = sum(1 for item in questions_data if item.get("source") == "Question Bank")
    ai_count = sum(1 for item in questions_data if item.get("source") == "AI Generated")
    if len(questions_data) < 5:
        st.warning(
            f"Only {len(questions_data)} of the intended 5 questions are available. "
            "You can still complete this assessment using the available questions."
        )
    if ai_count == 0:
        st.info(
            f"Gemini is temporarily unavailable or returned no valid questions. "
            f"Using {bank_count} unused curated question(s) instead."
        )

    questions = [
        item["question"] for item in questions_data
    ]

    form_key = (
        f"written_{mode_label}_{role_name}_{level}_{attempt}"
    )

    result_key = (
        f"written_result_{mode_label}_{role_name}_{level}_{attempt}"
    )

    st.caption(
        f"{len(questions_data)} questions | "
        f"{LEVEL_NAMES.get(level, f'Level {level}')} | "
        "One Gemini evaluation request after submission"
    )

    with st.form(form_key):

        answers = []

        for number, item in enumerate(
            questions_data,
            start=1,
        ):

            st.markdown(
                f"**Q{number}. {item['question']}**"
            )

            st.caption(
                f"Skill: {item.get('skill', 'Role Knowledge')} | "
                f"Source: {item.get('source', 'Question Bank')}"
            )

            answer = st.text_area(
                "Your answer",
                height=160,
                key=(
                    f"written_answer_{mode_label}_{role_name}_"
                    f"{level}_{attempt}_{number}"
                ),
            )

            answers.append(answer)
            st.divider()

        submitted = st.form_submit_button(
            "Submit for AI Evaluation",
            type="primary",
            use_container_width=True,
        )

    if submitted:

        if any(not answer.strip() for answer in answers):
            st.warning("Please answer all questions.")

        else:

            with st.spinner("Gemini is evaluating your responses..."):

                try:

                    result = evaluate_written_answers(
                        mode_label,
                        role_name,
                        questions,
                        answers,
                    )

                    weak = result.get("weak_areas", [])
                    score = round(result["average_score"] * 10)

                    save_attempt(
                        mode_label,
                        role_name,
                        score,
                        weak,
                        questions=questions_data,
                        level=level,
                        question_mode=mode,
                    )

                    st.session_state[result_key] = result
                    st.rerun()

                except Exception as error:
                    st.error(f"Evaluation failed: {error}")

    if result_key in st.session_state:
        display_written_result(
            st.session_state[result_key]
        )


# ==================================================
# 11. SESSION STATE
# ==================================================

if "student_profile" not in st.session_state:
    st.session_state["student_profile"] = get_latest_profile()

if "practice_attempts" not in st.session_state:
    st.session_state["practice_attempts"] = []


# ==================================================
# 12. PROFILE ONBOARDING
# ==================================================

st.header("👤 Student Profile")

with st.expander(
    "Create or update your profile",
    expanded=st.session_state["student_profile"] is None,
):

    previous_profile = (
        st.session_state.get("student_profile") or {}
    )

    domain_options = ["Not sure yet"] + ALL_DOMAINS

    previous_domain = previous_profile.get(
        "target_domain",
        "Not sure yet",
    )

    domain_index = (
        domain_options.index(previous_domain)
        if previous_domain in domain_options
        else 0
    )

    target_domain = st.selectbox(
        "Preferred Career Domain",
        domain_options,
        index=domain_index,
        key="profile_target_domain",
    )

    available_roles = (
        get_roles(target_domain)
        if target_domain != "Not sure yet"
        else ALL_ROLES
    )

    role_options = ["Not sure yet"] + available_roles

    previous_role = previous_profile.get(
        "target_role",
        "Not sure yet",
    )

    role_index = (
        role_options.index(previous_role)
        if previous_role in role_options
        else 0
    )

    with st.form("profile_form"):

        name = st.text_input(
            "Your Name",
            value=previous_profile.get("name", ""),
        )

        degree_options = [
            "B.Tech",
            "B.E.",
            "B.Sc.",
            "BCA",
            "MCA",
            "M.Tech",
            "Other",
        ]

        previous_degree = previous_profile.get(
            "degree",
            "B.Tech",
        )

        degree = st.selectbox(
            "Degree",
            degree_options,
            index=(
                degree_options.index(previous_degree)
                if previous_degree in degree_options
                else 0
            ),
        )

        branch = st.text_input(
            "Branch / Specialisation",
            value=previous_profile.get("branch", ""),
        )

        year_options = [
            "1st Year",
            "2nd Year",
            "3rd Year",
            "4th Year",
            "Graduate",
        ]

        previous_year = previous_profile.get(
            "year",
            "1st Year",
        )

        year = st.selectbox(
            "Current Year",
            year_options,
            index=(
                year_options.index(previous_year)
                if previous_year in year_options
                else 0
            ),
        )

        interests = st.multiselect(
            "Career Interests",
            ALL_DOMAINS,
            default=[
                item
                for item in previous_profile.get("interests", [])
                if item in ALL_DOMAINS
            ],
        )

        target_role = st.selectbox(
            "Target Career Role",
            role_options,
            index=role_index,
        )

        st.write("### Current Skills")

        previous_skills = (
            previous_profile.get("current_skills", {}) or {}
        )

        selected_skills = st.multiselect(
            "Select skills you currently know",
            ALL_SKILLS,
            default=[
                skill
                for skill in previous_skills
                if skill in ALL_SKILLS
            ],
        )

        skill_levels = {}

        for skill in selected_skills:

            previous_level = int(
                previous_skills.get(skill, 2)
            )

            skill_levels[skill] = st.slider(
                f"{skill} proficiency",
                1,
                5,
                min(5, max(1, previous_level)),
                key=f"profile_skill_{skill}",
            )

        st.caption(
            "1 = Beginner | 2 = Basic | 3 = Intermediate | "
            "4 = Advanced | 5 = Strong"
        )

        experience = st.text_area(
            "Experience / Internships",
            value=previous_profile.get("experience", ""),
        )

        projects = st.text_area(
            "Projects completed",
            value=previous_profile.get("projects", ""),
        )

        certifications = st.text_area(
            "Certifications",
            value=previous_profile.get("certifications", ""),
        )

        previous_hours = int(
            previous_profile.get("learning_hours_per_week", 10)
        )

        learning_hours = st.slider(
            "Available learning hours per week",
            1,
            40,
            min(40, max(1, previous_hours)),
        )

        timeline_options = [4, 8, 12, 16, 24, 36, 52]

        previous_timeline = previous_profile.get(
            "target_timeline_weeks",
            12,
        )

        timeline_index = (
            timeline_options.index(previous_timeline)
            if previous_timeline in timeline_options
            else 2
        )

        timeline = st.selectbox(
            "Target learning timeline",
            timeline_options,
            index=timeline_index,
            format_func=lambda value: f"{value} weeks",
        )

        preference_options = [
            "Project-based learning",
            "Video tutorials",
            "Documentation",
            "Practical exercises",
            "Quizzes",
            "Online courses",
        ]

        preferences = st.multiselect(
            "Preferred learning methods",
            preference_options,
            default=[
                item
                for item in previous_profile.get(
                    "learning_preferences",
                    [],
                )
                if item in preference_options
            ],
        )

        constraints = st.text_area(
            "Learning constraints",
            value=previous_profile.get("constraints", ""),
        )

        profile_submitted = st.form_submit_button(
            "Save My Profile",
            type="primary",
            use_container_width=True,
        )

    if profile_submitted:

        if not name.strip():
            st.error("Please enter your name.")

        elif not branch.strip():
            st.error("Please enter your branch.")

        elif not interests:
            st.error("Please select at least one career interest.")

        else:

            # Preserve the same ID when editing an existing profile.
            old_profile = (
                st.session_state.get("student_profile")
                or get_latest_profile()
                or {}
            )

            profile_data = {
                "student_id": old_profile.get("student_id"),
                "name": name.strip(),
                "degree": degree,
                "branch": branch.strip(),
                "year": year,
                "interests": interests,
                "target_domain": target_domain,
                "target_role": target_role,
                "current_skills": skill_levels,
                "experience": experience,
                "projects": projects,
                "certifications": certifications,
                "learning_hours_per_week": learning_hours,
                "target_timeline_weeks": timeline,
                "learning_preferences": preferences,
                "constraints": constraints,

                # Preserve the latest assessment weaknesses.
                "assessment_weak_skills": old_profile.get(
                    "assessment_weak_skills",
                    [],
                ),
            }

            # save_profile returns the existing or new student ID.
            saved_id = save_profile(profile_data)

            profile_data["student_id"] = saved_id

            st.session_state["student_profile"] = profile_data

            st.success("Profile saved successfully!")
            st.rerun()


# ==================================================
# 13. MAIN APPLICATION — FIVE SECTIONS
# ==================================================

profile = st.session_state.get("student_profile")

if profile:

    role = get_recommended_role(profile)

    if not role:
        st.warning(
            "Select a target role or career interest in your profile."
        )
        st.stop()

    st.divider()

    st.header(
        f"Welcome, {profile.get('name', 'there')}! 👋"
    )

    tabs = st.tabs([
        "🏠 Dashboard",
        "📊 Skill Analysis",
        "🗺️ Personalised Roadmap",
        "🎯 Practice Arena",
        "📈 Progress Tracking",
    ])

    # ==================================================
    # 13.1 DASHBOARD
    # ==================================================

    with tabs[0]:

        st.subheader("Your Career Dashboard")

        c1, c2, c3 = st.columns(3)

        c1.metric("Target Role", role)

        c2.metric(
            "Learning Hours / Week",
            f"{profile.get('learning_hours_per_week', 10)} hrs",
        )

        c3.metric(
            "Learning Timeline",
            f"{profile.get('target_timeline_weeks', 12)} weeks",
        )

        st.write("### Your Profile")

        st.write(f"**Degree:** {profile.get('degree', '')}")
        st.write(f"**Branch:** {profile.get('branch', '')}")
        st.write(f"**Year:** {profile.get('year', '')}")

        st.write(
            "**Interests:** "
            + ", ".join(profile.get("interests", []) or [])
        )

        reported = profile.get("current_skills", {}) or {}

        st.write(
            "**Reported Skills:** "
            + (
                ", ".join(reported.keys())
                if reported
                else "None"
            )
        )

        st.divider()

        st.subheader("Recommended Career Paths")

        for item in recommend_careers(profile)[:3]:

            st.write(
                f"**{item['role']} — {item['score']}% profile match**"
            )

            st.progress(
                min(item["score"] / 100, 1.0)
            )

            st.caption(
                f"Domain: {item['domain']} | "
                f"Reported skills: {item['matched']} of {item['total']}"
            )

        history = get_attempt_history(profile)

        st.divider()
        st.subheader("Assessment Snapshot")

        if history:

            latest = history[-1]

            a, b, c = st.columns(3)

            a.metric(
                "Assessments Completed",
                len(history),
            )

            b.metric(
                "Latest Score",
                f"{latest.get('score', 0)}%",
            )

            c.metric(
                "Latest Assessment",
                latest.get("mode", ""),
            )

        else:

            st.info(
                "Complete your initial assessments to see your progress."
            )


    # ==================================================
    # 13.2 SKILL GAP ANALYSIS
    # ==================================================

    with tabs[1]:

        st.subheader("Your Skill Gap Analysis")
        st.caption(f"Target role: {role}")

        gaps = calculate_skill_gaps(profile)

        if not gaps:
            st.info(
                "No skill requirements are available for this role."
            )

        for item in gaps:

            st.write(f"**{item['skill']}**")

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "Your Level",
                (
                    item["current"]
                    if item["current"] is not None
                    else "Not reported"
                ),
            )

            c2.metric(
                "Required Level",
                item["required"],
            )

            c3.write(
                f"**Status:** {item['status']}"
            )

            if item["current"] is not None:

                st.progress(
                    min(
                        item["current"] / item["required"],
                        1.0,
                    )
                )

            if item["status"] == "Needs practice":
                st.warning(item["assessment_note"])

            elif item["status"] == "Assessment mismatch":
                st.warning(item["assessment_note"])

            elif item["status"] == "Skill gap":
                st.info(
                    f"Improve by approximately {item['gap']} level(s)."
                )

            elif item["status"] == "Requirement met":
                st.success(
                    "Your reported proficiency meets the initial requirement."
                )

            else:
                st.caption(
                    "Current proficiency has not been reported."
                )

            st.divider()


    # ==================================================
    # 13.3 PERSONALISED ROADMAP
    # ==================================================

    with tabs[2]:

        st.subheader("Your Personalised Learning Roadmap")

        roadmap, roadmap_role = generate_learning_roadmap(profile)

        if roadmap:

            st.success(
                f"Learning path: {roadmap_role}"
            )

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "Duration",
                f"{len(roadmap)} weeks",
            )

            c2.metric(
                "Hours / Week",
                f"{profile.get('learning_hours_per_week', 10)} hrs",
            )

            c3.metric(
                "Total Hours",
                (
                    f"{len(roadmap) * profile.get('learning_hours_per_week', 10)} hrs"
                ),
            )

            st.caption(
                "Suggested weekly allocation: 40% concepts, "
                "40% practical work, 20% revision and assessment."
            )

            for item in roadmap:

                with st.expander(
                    f"Week {item['week']} — {item['skill']}"
                ):

                    st.write(
                        f"**Time:** {item['hours']} hours"
                    )

                    st.write(
                        f"**Activity:** {item['activity']}"
                    )

                    if item["project"]:
                        st.success(
                            f"**Final Project:** {item['project']}"
                        )

        else:

            st.warning(
                "A roadmap could not be generated."
            )


    def render_track_level_area(history, role, skills, track, mode):
        """Render the next level button and active assessment inside its own track."""
        st.divider()
        st.subheader(f"{track} — Level Progress")

        unlocked_level = get_level(history, track, role)
        active_key = f"active_level_{role}_{mode}"

        if unlocked_level == 0:
            st.warning(
                "Pass the initial assessment with at least 60% to unlock Level 1 "
                "for this track."
            )
            return

        level_three = next((
            item for item in reversed(history or [])
            if item.get("role") == role
            and item.get("mode") == f"Level 3 {track}"
        ), None)
        if level_three and float(level_three.get("score", 0) or 0) >= 60:
            st.success("You have completed all three levels for this assessment type.")
            return

        level = min(unlocked_level, 3)
        attempt = get_level_attempt(history, role, level, mode=track)
        st.success(f"Level {level} unlocked: {LEVEL_NAMES.get(level, f'Level {level}')} ")

        if st.session_state.get(active_key) != level:
            if st.button(
                f"Generate Level {level} {track} Assessment",
                type="primary",
                key=f"generate_{role}_{mode}_level_{level}",
                use_container_width=True,
            ):
                st.session_state[active_key] = level
                st.rerun()
            return

        if st.button(
            "Hide this assessment",
            key=f"hide_{role}_{mode}_level_{level}",
        ):
            st.session_state[active_key] = None
            st.rerun()

        st.caption(f"Attempt {attempt} · This track progresses independently.")
        mode_label = f"Level {level} {track}"
        if mode == "mcq":
            render_mcq_assessment(role, skills, level, attempt, mode_label)
        else:
            render_written_assessment(role, skills, level, attempt, mode, mode_label)



    # ==================================================
    # 13.4 PRACTICE ARENA
    # ==================================================

    with tabs[3]:

        st.subheader("🎯 Practice Arena")
        st.write(
            "Complete each initial assessment. Each assessment type has "
            "its own independent level progression."
        )

        history = get_attempt_history(profile)
        role_skills = get_role_skills(role)

        st.info(
            "Pass an assessment with at least 60% to unlock the next level "
            "for that assessment type. MCQ, Short Answers, and Mock Interview "
            "progress independently."
        )

        practice_tabs = st.tabs([
            "MCQ Practice",
            "Short Answers",
            "Mock Interview",
        ])

        # ----------------------------------------------
        # MCQ TRACK: INITIAL + INDEPENDENT LEVELS
        # ----------------------------------------------
        with practice_tabs[0]:
            st.write(f"**Assessment Role:** {role}")
            mcq_done = show_completed_track(history, role, "MCQ")
            if not mcq_done:
                render_mcq_assessment(role, role_skills, 0, 1, "MCQ")

            render_track_level_area(
                history=history,
                role=role,
                skills=role_skills,
                track="MCQ",
                mode="mcq",
            )

        # ----------------------------------------------
        # SHORT ANSWER TRACK: INITIAL + LEVELS
        # ----------------------------------------------
        with practice_tabs[1]:
            st.write(f"**Assessment Role:** {role}")
            short_done = show_completed_track(history, role, "Short Answer")

            if not short_done:
                questions_data = get_cached_initial_written_questions(
                    role, role_skills, "short"
                )
                if not questions_data:
                    st.warning(
                        "No initial short-answer questions are available. "
                        "Gemini may be temporarily unavailable."
                    )
                    if st.button("Retry initial questions", key=f"retry_initial_short_{role}"):
                        st.session_state.pop(f"initial_questions_short_{role}", None)
                        st.rerun()
                else:
                    questions = [item["question"] for item in questions_data]
                    result_key = f"initial_short_result_{role}"
                    with st.form(f"initial_short_form_{role}"):
                        answers = []
                        for number, item in enumerate(questions_data, start=1):
                            st.markdown(f"**Q{number}. {item['question']}**")
                            st.caption(
                                f"Skill: {item.get('skill', 'General')} | "
                                f"Source: {item.get('source', 'Question Bank')}"
                            )
                            answers.append(st.text_area(
                                "Your answer", height=160,
                                key=f"initial_short_{role}_{number}"
                            ))
                            st.divider()
                        submitted = st.form_submit_button(
                            "Submit Short Answers", type="primary",
                            use_container_width=True
                        )

                    if submitted:
                        if any(not answer.strip() for answer in answers):
                            st.warning("Please answer all questions.")
                        else:
                            with st.spinner("Gemini is evaluating your answers..."):
                                try:
                                    result = evaluate_written_answers(
                                        "Initial Short Answer", role, questions, answers
                                    )
                                    save_attempt(
                                        "Short Answer", role,
                                        round(result["average_score"] * 10),
                                        result.get("weak_areas", []),
                                        questions=questions_data, level=0,
                                        question_mode="short",
                                    )
                                    st.session_state[result_key] = result
                                    st.rerun()
                                except Exception as error:
                                    st.error(f"Evaluation failed: {error}")
                    if result_key in st.session_state:
                        display_written_result(st.session_state[result_key])

            render_track_level_area(
                history=history,
                role=role,
                skills=role_skills,
                track="Short Answer",
                mode="short",
            )

        # ----------------------------------------------
        # MOCK INTERVIEW TRACK: INITIAL + LEVELS
        # ----------------------------------------------
        with practice_tabs[2]:
            st.write(f"**Interview Role:** {role}")
            interview_done = show_completed_track(history, role, "Mock Interview")

            if not interview_done:
                interview_data = get_cached_initial_written_questions(
                    role, role_skills, "interview"
                )
                if not interview_data:
                    st.warning(
                        "No initial mock-interview questions are available. "
                        "Gemini may be temporarily unavailable."
                    )
                    if st.button("Retry initial questions", key=f"retry_initial_interview_{role}"):
                        st.session_state.pop(f"initial_questions_interview_{role}", None)
                        st.rerun()
                else:
                    interview_questions = [item["question"] for item in interview_data]
                    result_key = f"initial_interview_result_{role}"
                    with st.form(f"initial_interview_form_{role}"):
                        answers = []
                        for number, item in enumerate(interview_data, start=1):
                            st.markdown(f"**Question {number}: {item['question']}**")
                            st.caption(
                                f"Skill: {item.get('skill', 'Role Knowledge')} | "
                                f"Source: {item.get('source', 'Question Bank')}"
                            )
                            answers.append(st.text_area(
                                "Your response", height=180,
                                key=f"initial_interview_{role}_{number}"
                            ))
                            st.divider()
                        submitted = st.form_submit_button(
                            "Finish Interview and Get Feedback", type="primary",
                            use_container_width=True
                        )

                    if submitted:
                        if any(not answer.strip() for answer in answers):
                            st.warning("Please answer all questions.")
                        else:
                            with st.spinner("Your interviewer is reviewing your answers..."):
                                try:
                                    result = evaluate_written_answers(
                                        "Initial Mock Interview", role,
                                        interview_questions, answers
                                    )
                                    save_attempt(
                                        "Mock Interview", role,
                                        round(result["average_score"] * 10),
                                        result.get("weak_areas", []),
                                        questions=interview_data, level=0,
                                        question_mode="interview",
                                    )
                                    st.session_state[result_key] = result
                                    st.rerun()
                                except Exception as error:
                                    st.error(f"Interview evaluation failed: {error}")
                    if result_key in st.session_state:
                        display_written_result(st.session_state[result_key])

            render_track_level_area(
                history=history,
                role=role,
                skills=role_skills,
                track="Mock Interview",
                mode="interview",
            )

    # ==================================================
    # 13.5 PROGRESS TRACKING
    # ==================================================

    with tabs[4]:

        st.subheader("Your Learning Progress")

        attempts = get_attempt_history(profile)

        if not attempts:

            st.info(
                "Complete an assessment to start tracking your progress."
            )

        else:

            role_attempts = [
                item
                for item in attempts
                if item.get("role") == role
            ]

            visible_attempts = role_attempts or attempts

            average = round(
                sum(
                    item.get("score", 0)
                    for item in visible_attempts
                ) / len(visible_attempts),
                1,
            )

            best = max(
                item.get("score", 0)
                for item in visible_attempts
            )

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "Total Attempts",
                len(visible_attempts),
            )

            c2.metric(
                "Average Score",
                f"{average}%",
            )

            c3.metric(
                "Best Score",
                f"{best}%",
            )

            st.divider()

            st.subheader("Assessment History")

            st.dataframe(
                [
                    {
                        "Date": item.get("date", ""),
                        "Assessment": item.get("mode", ""),
                        "Role": item.get("role", ""),
                        "Score": f"{item.get('score', 0)}%",
                        "Weak Areas": (
                            ", ".join(
                                item.get("weak_skills", []) or []
                            )
                            or "None"
                        ),
                    }
                    for item in visible_attempts
                ],
                use_container_width=True,
                hide_index=True,
            )

            st.subheader("Score Trend")

            st.line_chart({
                "Score (%)": [
                    item.get("score", 0)
                    for item in visible_attempts
                ]
            })

            latest = visible_attempts[-1]

            st.write(
                f"**Latest assessment:** "
                f"{latest.get('mode', '')}"
            )

            st.write(
                "**Latest weak areas:** "
                + (
                    ", ".join(
                        latest.get("weak_skills", []) or []
                    )
                    or "None"
                )
            )

            st.caption(
                "Assessment history is stored in the local SQLite database."
            )

else:

    st.info(
        "Create your student profile to access your Dashboard, "
        "Skill Analysis, Personalised Roadmap, Practice Arena "
        "and Progress Tracking."
    )


# ==================================================
# 14. FOOTER
# ==================================================

st.divider()

st.caption(
    "PathPilot AI | Discover your path. Bridge your gaps. Build your future."
)
