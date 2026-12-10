
import json
import hashlib
import re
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
    save_roadmap,
    get_roadmap,
    update_roadmap_task,
    is_username_available,
    get_profile_by_username_or_id,
    get_all_profiles,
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

# 1. PAGE CONFIGURATION

st.set_page_config(
    page_title="PathPilot AI",
    page_icon="🧭",
    layout="wide",
)


# PATHPILOT AI - GLOBAL UI THEME

# PATHPILOT AI - FORM INPUT VISIBILITY FIX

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

# 2. DYNAMIC CAREER DATABASE

ALL_DOMAINS = get_domains()
ALL_ROLES = get_roles()
ALL_SKILLS = get_all_skills()

CAREER_REQUIREMENTS = {}

for career_role in ALL_ROLES:
    details = get_role_details(career_role) or {}
    CAREER_REQUIREMENTS[career_role] = {
        skill: 3 for skill in details.get("skills", [])
    }

# 3. CAREER FUNCTIONS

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

# 4. SKILL GAP ANALYSIS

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

# 5. PERSONALIZED LEARNING ROADMAP

def get_roadmap_fingerprint(profile, history):
    """
    Identify the profile and assessment state used to create a roadmap.
    A changed profile or new assessment produces a new fingerprint.
    """

    relevant_profile = {
        "target_role": profile.get("target_role"),
        "target_domain": profile.get("target_domain"),
        "current_skills": profile.get("current_skills", {}),
        "experience": profile.get("experience", ""),
        "projects": profile.get("projects", ""),
        "certifications": profile.get("certifications", ""),
        "learning_hours_per_week": profile.get(
            "learning_hours_per_week", 10
        ),
        "target_timeline_weeks": profile.get(
            "target_timeline_weeks", 12
        ),
        "learning_preferences": profile.get(
            "learning_preferences", []
        ),
        "constraints": profile.get("constraints", ""),
        "assessment_weak_skills": profile.get(
            "assessment_weak_skills", []
        ),
    }

    relevant_history = [
        {
            "mode": item.get("mode"),
            "score": item.get("score"),
            "weak_skills": item.get("weak_skills", []),
            "date": item.get("date"),
        }
        for item in history
        if item.get("role") == profile.get("target_role")
    ]

    content = json.dumps(
        {
            "profile": relevant_profile,
            "history": relevant_history,
        },
        sort_keys=True,
        ensure_ascii=False,
    )

    return hashlib.sha256(content.encode("utf-8")).hexdigest()



def create_local_roadmap(profile, role_name, gaps):
    """
    Create a structured local fallback roadmap.
    Prioritises skill gaps, covers required skills, and uses
    remaining weeks for project implementation and career preparation.
    """

    details = get_role_details(role_name) or {}

    required_skills = details.get("skills", []) or []
    optional_skills = details.get("optional_skills", []) or []
    projects = details.get("projects", []) or []

    weeks = max(1, int(profile.get("target_timeline_weeks", 12)))
    hours = max(1, int(profile.get("learning_hours_per_week", 10)))

    current_skills = profile.get("current_skills", {}) or {}
    preferences = profile.get("learning_preferences", []) or []

    experience = profile.get("experience", "").strip()
    existing_projects = profile.get("projects", "").strip()

    
    # 1. PRIORITISE SKILL GAPS

    priority_statuses = {
        "Needs practice",
        "Skill gap",
        "Assessment mismatch",
        "Not reported",
    }

    priority_skills = [
        item["skill"]
        for item in gaps
        if item.get("status") in priority_statuses
    ]

    # Preserve the priority order from skill gap analysis.
    priority_skills = list(dict.fromkeys(priority_skills))

    # Include ALL required skills after the priority skills.
    remaining_required = [
        skill for skill in required_skills
        if skill not in priority_skills
    ]

    # Optional skills are considered only after required skills.
    remaining_optional = [
        skill for skill in optional_skills
        if skill not in priority_skills
        and skill not in remaining_required
    ]

    ordered_skills = list(dict.fromkeys(
        priority_skills
        + remaining_required
        + remaining_optional
    ))

    if not ordered_skills:
        ordered_skills = [f"Core concepts of {role_name}"]

    
    # 2. PREPARE PROJECT MILESTONES
    

    project_list = [
        project for project in projects
        if isinstance(project, str) and project.strip()
    ]

    if not project_list:
        project_list = [f"A practical {role_name} portfolio project"]

    project_phases = [
        "Project Planning and Design",
        "Core Implementation",
        "Integration and Feature Development",
        "Testing and Evaluation",
        "Improvement and Optimisation",
        "Final Deployment and Documentation",
    ]

    roadmap_weeks = []

    
    # 3. CREATE WEEK-BY-WEEK ROADMAP

    for week_number in range(1, weeks + 1):

        # Distribute all skills across the available weeks.
        start_index = ((week_number - 1) * len(ordered_skills)) // weeks
        end_index = (week_number * len(ordered_skills)) // weeks

        # If there are more skills than weeks, a week covers
        # multiple skills. If there are fewer skills, later
        # weeks become project-focused.
        week_skills = ordered_skills[start_index:end_index]

        is_project_week = len(week_skills) == 0

        if not is_project_week:
            skill = week_skills[0]
            skill_text = ", ".join(week_skills)

            reported_level = current_skills.get(skill)

            if reported_level is None:
                level_description = "Beginner foundation"
            elif reported_level <= 2:
                level_description = "Foundational learning and practice"
            elif reported_level == 3:
                level_description = "Practical application and improvement"
            else:
                level_description = "Advanced application and refinement"

            if len(week_skills) > 1:
                week_title = (
                    f"{skill_text} — Integrated skill development"
                )
            else:
                week_title = f"{skill} — {level_description}"

            objectives = [
                f"Understand the important concepts of {item}."
                for item in week_skills
            ]

            objectives.append(
                f"Apply the week's skills to practical {role_name} problems."
            )

            topics = []

            for item in week_skills:
                topics.extend([
                    f"Core concepts and foundations of {item}",
                    f"Important techniques and practical applications of {item}",
                    f"Using {item} in real-world {role_name} tasks",
                ])

            deliverable = (
                f"A practical exercise, implementation or notebook "
                f"demonstrating your understanding of {skill_text}."
            )

        else:
            # Do not cycle through the same two skills.
            # Use the remaining time for meaningful project work.
            phase_index = (week_number - len(ordered_skills) - 1)
            phase = project_phases[
                phase_index % len(project_phases)
            ]

            skill_text = "Project Development"
            week_title = f"{phase} — {role_name}"

            objectives = [
                f"Apply the required skills to a {role_name} project.",
                "Build and improve a working implementation.",
                "Evaluate the project against practical requirements.",
            ]

            topics = [
                "Project requirements and architecture",
                "Implementation and integration",
                "Testing, debugging and evaluation",
            ]

            deliverable = (
                f"A completed project milestone demonstrating "
                f"practical {role_name} capabilities."
            )

        # 4. SELECT PROJECT MILESTONE

        project = project_list[
            min(
                (week_number - 1) * len(project_list) // weeks,
                len(project_list) - 1,
            )
        ]

        # 5. PERSONALISE TASK INSTRUCTIONS
    
        learning_method = (
            ", ".join(preferences)
            if preferences
            else "a combination of learning and practical exercises"
        )

        if is_project_week:
            learn_description = (
                f"Study the architecture, tools and concepts needed "
                f"for the {project} milestone. Use {learning_method}."
            )

            practice_description = (
                f"Work through practical exercises related to "
                f"{phase.lower()}. Identify and solve implementation problems."
            )

            apply_description = (
                f"Implement the {project} milestone for your "
                f"{role_name} portfolio."
            )

        else:
            learn_description = (
                f"Study {skill_text}, focusing on its core concepts, "
                f"important techniques and relevance to {role_name}. "
                f"Use {learning_method}."
            )

            practice_description = (
                f"Solve practical exercises involving {skill_text}. "
                f"Work through examples and apply the concepts "
                f"to role-related problems."
            )

            apply_description = (
                f"Build a small implementation using {skill_text}. "
                f"Connect the work to the project milestone: {project}."
            )

        if experience:
            apply_description += (
                " Where relevant, build on the experience described "
                "in your student profile."
            )

        if existing_projects:
            apply_description += (
                " Consider improving or extending one of your "
                "existing projects where it fits this week's topic."
            )

        # Distribute hours and ensure they add up to weekly availability.
        task_hours = [
            round(hours * 0.35, 1),
            round(hours * 0.30, 1),
            round(hours * 0.25, 1),
        ]

        task_hours.append(
            round(hours - sum(task_hours), 1)
        )

        tasks = [
            {
                "id": f"w{week_number}_learn",
                "title": (
                    f"Learn {skill_text}"
                    if not is_project_week
                    else "Study project concepts"
                ),
                "description": learn_description,
                "hours": task_hours[0],
                "category": "Learning",
                "completed": False,
            },
            {
                "id": f"w{week_number}_practice",
                "title": (
                    f"Practise {skill_text}"
                    if not is_project_week
                    else "Practise implementation"
                ),
                "description": practice_description,
                "hours": task_hours[1],
                "category": "Practice",
                "completed": False,
            },
            {
                "id": f"w{week_number}_apply",
                "title": (
                    "Apply your knowledge"
                    if not is_project_week
                    else "Build project milestone"
                ),
                "description": apply_description,
                "hours": task_hours[2],
                "category": "Hands-on",
                "completed": False,
            },
            {
                "id": f"w{week_number}_review",
                "title": "Review and self-assess",
                "description": (
                    "Review your work, test what you have built, "
                    "identify mistakes and document what needs improvement."
                ),
                "hours": task_hours[3],
                "category": "Review",
                "completed": False,
            },
        ]

        completion_criteria = [
            "Complete the planned learning activities.",
            "Finish the practical exercises or project milestone.",
            "Review your work and document areas for improvement.",
        ]

        roadmap_weeks.append({
            "week": week_number,
            "title": week_title,
            "skill_focus": (
                week_skills if not is_project_week
                else ["Project Development"]
            ),
            "objectives": objectives,
            "topics": topics,
            "tasks": tasks,
            "deliverable": deliverable,
            "completion_criteria": completion_criteria,
            "project": project,
            "estimated_hours": hours,
        })

    # 6. RETURN COMPLETE ROADMAP

    return {
        "role": role_name,
        "duration_weeks": weeks,
        "hours_per_week": hours,
        "total_hours": weeks * hours,
        "personalisation_summary": (
            f"This roadmap prioritises {role_name} skill gaps, "
            "covers the role's required skills before optional skills, "
            "and uses the remaining weeks for practical project work. "
            "It also considers your reported proficiency, experience, "
            "existing projects, learning preferences and available time."
        ),
        "weeks": roadmap_weeks,
    }


def generate_ai_roadmap(profile, role_name, gaps, history):
    """
    Generate the complete roadmap using one Gemini request.
    """

    api_key = get_gemini_api_key()

    if not api_key:
        raise RuntimeError("Gemini API key is missing.")

    if genai is None:
        raise RuntimeError("Google GenAI SDK is unavailable.")

    details = get_role_details(role_name) or {}

    assessment_history = [
        item for item in history
        if item.get("role") == role_name
    ]

    current_skills = profile.get("current_skills", {}) or {}

    gap_context = [
        {
            "skill": item["skill"],
            "current_level": item["current"],
            "required_level": item["required"],
            "status": item["status"],
        }
        for item in gaps
    ]

    prompt = f"""
You are an expert career mentor and technical curriculum designer.

Create a highly personalised learning roadmap for a student.

STUDENT PROFILE:
{json.dumps(profile, ensure_ascii=False)}

TARGET ROLE:
{role_name}

CAREER DOMAIN:
{details.get("domain", "")}

REQUIRED SKILLS:
{json.dumps(details.get("skills", []), ensure_ascii=False)}

OPTIONAL SKILLS:
{json.dumps(details.get("optional_skills", []), ensure_ascii=False)}

SUGGESTED PROJECTS:
{json.dumps(details.get("projects", []), ensure_ascii=False)}

SKILL GAP ANALYSIS:
{json.dumps(gap_context, ensure_ascii=False)}

ASSESSMENT HISTORY:
{json.dumps(assessment_history, ensure_ascii=False)}

CURRENT SKILLS:
{json.dumps(current_skills, ensure_ascii=False)}

LEARNING PREFERENCES:
{json.dumps(profile.get("learning_preferences", []), ensure_ascii=False)}

LEARNING CONSTRAINTS:
{profile.get("constraints", "")}

TIME AVAILABLE:
{profile.get("learning_hours_per_week", 10)} hours per week.

TARGET DURATION:
{profile.get("target_timeline_weeks", 12)} weeks.

IMPORTANT PERSONALISATION RULES:

1. Do not treat the student as a complete beginner if they already
   have relevant skills or experience.
2. Prioritise assessment weaknesses and major skill gaps.
3. Do not waste weeks teaching skills the student already knows well.
4. Include required skills before optional skills.
5. Use projects and experience the student already has as a foundation.
6. Make the difficulty increase gradually.
7. Respect the weekly time limit.
8. Respect the student's learning preferences and constraints.
9. Distribute project milestones throughout the roadmap.
10. Every week must have specific, actionable learning activities.
11. Avoid vague tasks such as "learn the basics" without specifying topics.
12. Make the plan realistic for the student's target role.
13. Include a mixture of learning, practice, implementation and revision.
14. Do not invent completed projects, certifications or experience.

Return ONLY valid JSON using this structure:

{{
  "personalisation_summary": "Explain why this roadmap is suitable for this student.",
  "weeks": [
    {{
      "week": 1,
      "title": "Specific weekly title",
      "skill_focus": ["Skill 1", "Skill 2"],
      "objectives": ["Measurable objective"],
      "topics": ["Specific topic 1", "Specific topic 2"],
      "tasks": [
        {{
          "id": "w1_task1",
          "title": "Specific task title",
          "description": "Detailed actionable instructions",
          "hours": 2,
          "category": "Learning"
        }}
      ],
      "deliverable": "Something concrete the student must produce.",
      "completion_criteria": ["Measurable completion condition"],
      "project": "Project milestone or null",
      "estimated_hours": 10
    }}
  ]
}}

Generate exactly {profile.get("target_timeline_weeks", 12)} weeks.

Each week must have 3 to 5 tasks.
Task hours must add up to approximately the available weekly hours.
Use realistic topics and projects for this specific role.
"""

    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={"response_mime_type": "application/json"},
    )

    result = json.loads(response.text)

    generated_weeks = result.get("weeks", [])

    expected_weeks = int(
        profile.get("target_timeline_weeks", 12)
    )

    if len(generated_weeks) != expected_weeks:
        raise ValueError(
            f"Expected {expected_weeks} weeks but received "
            f"{len(generated_weeks)}."
        )

    for index, week in enumerate(generated_weeks, start=1):
        week["week"] = index

        tasks = week.get("tasks", [])

        if not isinstance(tasks, list) or not 3 <= len(tasks) <= 5:
            raise ValueError(
                f"Week {index} does not have 3 to 5 valid tasks."
            )

        for task_index, task in enumerate(tasks, start=1):
            task["id"] = f"w{index}_task{task_index}"
            task["completed"] = False

            task["hours"] = max(
                0,
                float(task.get("hours", 0))
            )

    result["role"] = role_name
    result["duration_weeks"] = expected_weeks
    result["hours_per_week"] = int(
        profile.get("learning_hours_per_week", 10)
    )
    result["total_hours"] = (
        expected_weeks * result["hours_per_week"]
    )

    return result


def generate_learning_roadmap(profile, history):
    role_name = get_recommended_role(profile)

    if not role_name:
        return None, None, None

    gaps = calculate_skill_gaps({
        **profile,
        "target_role": role_name,
    })

    fingerprint = get_roadmap_fingerprint(profile, history)

    saved = get_roadmap(
        profile.get("student_id"),
        fingerprint
    )

    if saved:
        return saved["roadmap"], fingerprint, "Saved roadmap"

    try:
        roadmap = generate_ai_roadmap(
            profile,
            role_name,
            gaps,
            history
        )
        source = "AI-generated roadmap"

    except Exception as error:
        st.warning(
            "Gemini could not generate the roadmap. "
            "A detailed local roadmap is being used instead. "
            f"Reason: {error}"
        )

        roadmap = create_local_roadmap(
            profile,
            role_name,
            gaps
        )
        source = "Local fallback roadmap"

    return roadmap, fingerprint, source

# 6. GEMINI WRITTEN-ANSWER EVALUATION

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

# 7. ASSESSMENT / PROGRESS HELPERS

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


def render_track_level_area(history, role, skills, track, mode):
    """
    Render the next available assessment level for one independent track.
    A score of at least 60% unlocks the next level.
    """

    initial_attempt = get_latest_track_attempt(
        history, role, track
    )

    # The initial assessment is already displayed separately above.
    if not initial_attempt:
        return

    initial_score = float(initial_attempt.get("score", 0))

    # If the initial assessment was failed, allow a fresh attempt.
    if initial_score < 60:
        st.warning(
            f"{track} initial assessment score was "
            f"{initial_score:g}%. You need 60% to unlock Level 1."
        )

        level = 0
        attempt = get_level_attempt(
            history, role, level, mode
        )
        mode_label = track

    else:
        level = get_level(history, mode, role)

        # Check whether the final level has already been passed.
        if level >= 3:
            final_attempt = get_latest_track_attempt(
                history, role, f"Level 3 {track}"
            )

            if final_attempt and float(
                final_attempt.get("score", 0)
            ) >= 60:
                st.success(
                    f"Congratulations! You have completed all "
                    f"levels of the {track} track."
                )
                return

        attempt = get_level_attempt(
            history, role, level, mode
        )
        mode_label = f"Level {level} {track}"

    st.divider()
    st.subheader(f"{mode_label} Assessment")

    if level > 0:
        st.info(
            f"Level {level} is unlocked. Score at least 60% "
            "to progress to the next level."
        )

    if mode == "mcq":
        render_mcq_assessment(
            role, skills, level, attempt, mode_label
        )
    else:
        render_written_assessment(
            role,
            skills,
            level,
            attempt,
            mode,
            mode_label,
        )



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

# 8. QUESTION FETCHING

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

# 9. MCQ ASSESSMENT RENDERING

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

# 10. WRITTEN ASSESSMENT RENDERING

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

# 11. SESSION STATE

if "student_profile" not in st.session_state:
    st.session_state["student_profile"] = get_latest_profile()

if "practice_attempts" not in st.session_state:
    st.session_state["practice_attempts"] = []



# ==================================================
# 12. PROFILE ONBOARDING
# ==================================================

st.header("👤 Student Profile")

# Switch to Update mode after successfully creating a profile.
if st.session_state.pop("switch_to_update", False):
    st.session_state["profile_action"] = "Update Existing Profile"

# Initialise profile-management state.
if "profile_update_loaded" not in st.session_state:
    st.session_state["profile_update_loaded"] = None

if "_profile_action_previous" not in st.session_state:
    st.session_state["_profile_action_previous"] = None

if "_profile_form_version" not in st.session_state:
    st.session_state["_profile_form_version"] = 0

# Check whether any profiles exist in the database.
saved_profiles = get_all_profiles()
has_saved_profiles = bool(saved_profiles)

st.caption(
    "Create a separate student profile or load an existing "
    "profile to update its information without losing history."
)

# --------------------------------------------------
# SELECT CREATE OR UPDATE
# --------------------------------------------------

if has_saved_profiles:

    profile_action = st.radio(
        "Choose an action",
        [
            "Create New Profile",
            "Update Existing Profile",
        ],
        horizontal=True,
        key="profile_action",
    )

else:
    profile_action = "Create New Profile"

is_update = profile_action == "Update Existing Profile"

# Detect switching between Create and Update.
previous_action = st.session_state.get(
    "_profile_action_previous"
)

if previous_action != profile_action:

    st.session_state["profile_update_loaded"] = None

    st.session_state["_profile_form_version"] += 1

    st.session_state["_profile_action_previous"] = profile_action

# --------------------------------------------------
# UPDATE MODE: LOOK UP EXISTING PROFILE FIRST
# --------------------------------------------------

if is_update:

    st.subheader("🔍 Find Your Existing Profile")

    st.write(
        "Enter the username or student ID of the profile "
        "you want to update."
    )

    with st.form("profile_lookup_form"):

        profile_identifier = st.text_input(
            "Username or Student ID",
            placeholder="Enter your username or student ID",
            key="profile_lookup_input",
        )

        load_profile_button = st.form_submit_button(
            "Load Profile",
            type="primary",
            use_container_width=True,
        )

    if load_profile_button:

        if not profile_identifier.strip():

            st.error("Please enter a username or student ID.")

        else:

            loaded_profile = get_profile_by_username_or_id(
                profile_identifier.strip()
            )

            if loaded_profile:

                st.session_state["profile_update_loaded"] = (
                    loaded_profile
                )

                # Make this the currently active student profile.
                st.session_state["student_profile"] = (
                    loaded_profile.copy()
                )

                # Generate fresh widget keys for the loaded profile.
                st.session_state["_profile_form_version"] += 1

                st.rerun()

            else:

                st.session_state["profile_update_loaded"] = None

                st.error(
                    "No profile found. Check the username or "
                    "student ID and try again."
                )

    previous_profile = (
        st.session_state.get("profile_update_loaded") or {}
    )

    if not previous_profile:

        st.info(
            "Load an existing profile to view and edit its details."
        )

# --------------------------------------------------
# CREATE MODE: START WITH A BLANK PROFILE
# --------------------------------------------------

else:

    previous_profile = {}

# --------------------------------------------------
# DISPLAY PROFILE FORM
# --------------------------------------------------

show_profile_form = (
    not is_update
    or bool(previous_profile.get("student_id"))
)

if show_profile_form:

    # A new version creates fresh widget keys whenever
    # the user switches modes or loads another profile.
    mode_key = (
        f"{'update' if is_update else 'create'}_"
        f"{st.session_state['_profile_form_version']}"
    )

    if is_update:

        st.success(
            f"Loaded profile: {previous_profile.get('name', '')}"
        )

        st.caption(
            f"Username: {previous_profile.get('username', '')}"
        )

        st.caption(
            f"Student ID: {previous_profile.get('student_id', '')}"
        )

    # --------------------------------------------------
    # CAREER DOMAIN AND ROLE SELECTION
    # --------------------------------------------------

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
        key=f"profile_target_domain_{mode_key}",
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

    # --------------------------------------------------
    # PROFILE FORM
    # --------------------------------------------------

    form_title = (
        "Update Your Existing Profile"
        if is_update
        else "Create a New Profile"
    )

    with st.expander(form_title, expanded=True):

        with st.form(f"profile_form_{mode_key}"):

            # Basic details
            name = st.text_input(
                "Your Name",
                value=previous_profile.get("name", ""),
                key=f"profile_name_{mode_key}",
            )

            username = st.text_input(
                "Choose a Username",
                value=previous_profile.get("username", ""),
                placeholder="e.g. sai_vishitha01",
                help=(
                    "3-30 characters. Letters, numbers and "
                    "underscores only."
                ),
                key=f"profile_username_{mode_key}",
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
                key=f"profile_degree_{mode_key}",
            )

            branch = st.text_input(
                "Branch / Specialisation",
                value=previous_profile.get("branch", ""),
                key=f"profile_branch_{mode_key}",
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
                key=f"profile_year_{mode_key}",
            )

            # Career interests
            interests = st.multiselect(
                "Career Interests",
                ALL_DOMAINS,
                default=[
                    item
                    for item in previous_profile.get(
                        "interests", []
                    )
                    if item in ALL_DOMAINS
                ],
                key=f"profile_interests_{mode_key}",
            )

            target_role = st.selectbox(
                "Target Career Role",
                role_options,
                index=role_index,
                key=f"profile_target_role_{mode_key}",
            )

            # Current skills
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
                key=f"profile_selected_skills_{mode_key}",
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
                    key=f"profile_skill_{mode_key}_{skill}",
                )

            st.caption(
                "1 = Beginner | 2 = Basic | 3 = Intermediate | "
                "4 = Advanced | 5 = Strong"
            )

            # Experience and projects
            experience = st.text_area(
                "Experience / Internships",
                value=previous_profile.get("experience", ""),
                key=f"profile_experience_{mode_key}",
            )

            projects = st.text_area(
                "Projects completed",
                value=previous_profile.get("projects", ""),
                key=f"profile_projects_{mode_key}",
            )

            certifications = st.text_area(
                "Certifications",
                value=previous_profile.get("certifications", ""),
                key=f"profile_certifications_{mode_key}",
            )

            # Learning availability
            previous_hours = int(
                previous_profile.get(
                    "learning_hours_per_week",
                    10,
                )
            )

            learning_hours = st.slider(
                "Available learning hours per week",
                1,
                40,
                min(40, max(1, previous_hours)),
                key=f"profile_hours_{mode_key}",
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
                key=f"profile_timeline_{mode_key}",
            )

            # Learning preferences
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
                key=f"profile_preferences_{mode_key}",
            )

            constraints = st.text_area(
                "Learning constraints",
                value=previous_profile.get("constraints", ""),
                key=f"profile_constraints_{mode_key}",
            )

            submit_label = (
                "Update Existing Profile"
                if is_update
                else "Create New Profile"
            )

            profile_submitted = st.form_submit_button(
                submit_label,
                type="primary",
                use_container_width=True,
            )

        # --------------------------------------------------
        # SAVE PROFILE
        # --------------------------------------------------

        if profile_submitted:

            clean_username = username.strip()

            if not name.strip():

                st.error("Please enter your name.")

            elif not re.fullmatch(
                r"[a-zA-Z0-9_]{3,30}",
                clean_username,
            ):

                st.error(
                    "Username must contain 3-30 characters "
                    "using only letters, numbers and underscores."
                )

            else:

                old_username = str(
                    previous_profile.get("username", "")
                ).strip()

                # An unchanged username belongs to this profile,
                # so it should not be treated as a duplicate.
                username_is_same = (
                    is_update
                    and clean_username.lower()
                    == old_username.lower()
                )

                username_is_available = (
                    username_is_same
                    or is_username_available(
                        clean_username,
                        exclude_student_id=(
                            previous_profile.get("student_id")
                            if is_update
                            else None
                        ),
                    )
                )

                if not username_is_available:

                    st.error(
                        "This username is already taken. "
                        "Choose another one."
                    )

                elif not branch.strip():

                    st.error("Please enter your branch.")

                elif not interests:

                    st.error(
                        "Please select at least one career interest."
                    )

                else:

                    if is_update:

                        # Preserve the exact loaded student's ID
                        # and assessment-related information.
                        student_id = previous_profile.get(
                            "student_id"
                        )

                        if not student_id:

                            st.error(
                                "Could not identify this profile. "
                                "Please load it again."
                            )

                            st.stop()

                        assessment_weak_skills = (
                            previous_profile.get(
                                "assessment_weak_skills",
                                [],
                            )
                        )

                    else:

                        # New profile: database generates a new ID.
                        student_id = None
                        assessment_weak_skills = []

                    profile_data = {
                        "student_id": student_id,
                        "username": clean_username,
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
                        "assessment_weak_skills": (
                            assessment_weak_skills
                        ),
                    }

                    saved_id = save_profile(profile_data)

                    profile_data["student_id"] = saved_id

                    # Make the saved profile the active profile.
                    st.session_state["student_profile"] = (
                        profile_data
                    )

                    if is_update:

                        st.success(
                            "Profile updated successfully! "
                            "Your existing assessment history is preserved."
                        )

                        st.session_state["profile_update_loaded"] = (
                            profile_data.copy()
                        )

                    else:

                        st.success(
                            "New student profile created successfully!"
                        )

                        st.session_state["switch_to_update"] = True

                    st.rerun()

# 13. MAIN APPLICATION — FIVE SECTIONS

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

    # 13.1 DASHBOARD
    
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

    # 13.2 SKILL GAP ANALYSIS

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

    # 13.3 PERSONALISED ROADMAP
    
    with tabs[2]:

        st.subheader("Your Personalised Learning Roadmap")

        history = get_attempt_history(profile)

        fingerprint = get_roadmap_fingerprint(profile, history)

        saved_roadmap = get_roadmap(
            profile.get("student_id"),
            fingerprint
        )

        if saved_roadmap:
            roadmap = saved_roadmap["roadmap"]
            source = roadmap.get("source", "Saved roadmap (original source unknown)")
        else:
            roadmap = None
            source = None

        col1, col2 = st.columns([3, 1])

        with col1:
            st.write(
                "A learning plan built around your skills, "
                "assessment results, experience and career goal."
            )

        with col2:
            regenerate = st.button(
                "Regenerate Roadmap",
                use_container_width=True,
                key="regenerate_roadmap"
            )

        if regenerate:
            roadmap = None
            saved_roadmap = None

        if roadmap is None:

            if st.button(
                "Generate My Personalised Roadmap",
                type="primary",
                use_container_width=True,
                key="generate_personalised_roadmap"
            ) or regenerate:

                with st.spinner(
                    "Building your personalised career roadmap..."
                ):

                    gaps = calculate_skill_gaps({
                        **profile,
                        "target_role": role,
                    })

                    try:
                        roadmap = generate_ai_roadmap(
                            profile,
                            role,
                            gaps,
                            history
                        )
                        source = "AI-generated roadmap"

                    except Exception as error:
                        st.warning(
                            "AI generation is unavailable. "
                            "Using the detailed local fallback. "
                            f"Details: {error}"
                        )

                        roadmap = create_local_roadmap(
                            profile,
                            role,
                            gaps
                        )
                        source = "Local fallback roadmap"

                    fingerprint = get_roadmap_fingerprint(
                        profile,
                        history
                    )

                    roadmap["source"] = source
                    save_roadmap(
                        profile.get("student_id"),
                        role,
                        fingerprint,
                        roadmap
                    )

                    st.rerun()

        if roadmap:

            st.success(f"Roadmap source: {source}")

            weeks = roadmap.get("weeks", [])

            total_tasks = sum(
                len(week.get("tasks", []))
                for week in weeks
            )

            completed_tasks = sum(
                1
                for week in weeks
                for task in week.get("tasks", [])
                if task.get("completed", False)
            )

            completion = (
                completed_tasks / total_tasks
                if total_tasks else 0
            )

            c1, c2, c3, c4 = st.columns(4)

            c1.metric(
                "Target Role",
                role
            )

            c2.metric(
                "Duration",
                f"{roadmap.get('duration_weeks', len(weeks))} weeks"
            )

            c3.metric(
                "Total Learning Hours",
                roadmap.get("total_hours", 0)
            )

            c4.metric(
                "Tasks Completed",
                f"{completed_tasks}/{total_tasks}"
            )

            st.write("### Overall Roadmap Progress")

            st.progress(completion)

            st.caption(
                f"{round(completion * 100)}% of your roadmap tasks completed."
            )

            st.divider()

            st.write("### Why this roadmap is personalised")

            st.write(
                roadmap.get(
                    "personalisation_summary",
                    "This roadmap is based on your profile and target role."
                )
            )

            for week in weeks:

                week_number = week.get("week", 0)
                tasks = week.get("tasks", [])

                week_completed = sum(
                    1 for task in tasks
                    if task.get("completed", False)
                )

                week_progress = (
                    week_completed / len(tasks)
                    if tasks else 0
                )

                with st.expander(
                    f"Week {week_number}: {week.get('title', 'Learning Plan')} "
                    f"— {week_completed}/{len(tasks)} tasks completed",
                    expanded=(week_number == 1)
                ):

                    st.progress(week_progress)

                    st.write("### Learning Objectives")

                    for objective in week.get("objectives", []):
                        st.write(f"- {objective}")

                    st.write("### Topics to Cover")

                    for topic in week.get("topics", []):
                        st.write(f"- {topic}")

                    st.write("### Weekly Tasks")

                    for task in tasks:

                        task_id = task.get("id", "")
                        task_key = (
                            f"roadmap_{fingerprint}_"
                            f"{week_number}_{task_id}"
                        )

                        completed = st.checkbox(
                            f"{task.get('title', 'Task')} "
                            f"({task.get('hours', 0)} hrs)",
                            value=task.get("completed", False),
                            key=task_key
                        )

                        if completed != task.get("completed", False):

                            update_roadmap_task(
                                profile.get("student_id"),
                                fingerprint,
                                week_number,
                                task_id,
                                completed
                            )

                            st.rerun()

                        st.caption(
                            f"{task.get('category', 'Activity')}: "
                            f"{task.get('description', '')}"
                        )

                    st.write("### Expected Deliverable")

                    st.info(
                        week.get(
                            "deliverable",
                            "Complete the week's practical work."
                        )
                    )

                    st.write("### Completion Criteria")

                    for criterion in week.get(
                        "completion_criteria", []
                    ):
                        st.write(f"- {criterion}")

                    if week.get("project"):
                        st.success(
                            f"**Project milestone:** {week['project']}"
                        )

                    st.caption(
                        f"Estimated time: "
                        f"{week.get('estimated_hours', 0)} hours"
                    )

            st.divider()

            st.caption(
                "Your roadmap and task completion status are saved "
                "in the PathPilot database."
            )

        else:

            st.info(
                "Generate your personalised roadmap to see your "
                "weekly learning plan."
            )

    # 13.4 PRACTICE ARENA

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

    # 13.5 PROGRESS TRACKING
    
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

# 14. FOOTER

st.divider()

st.caption(
    "PathPilot AI | Discover your path. Bridge your gaps. Build your future."
)
