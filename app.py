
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
)

from AI_engine.career_data import (
    get_domains,
    get_roles,
    get_role_details,
    get_all_skills
)


# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="PathPilot AI",
    page_icon="🧭",
    layout="wide"
)

init_db()

st.title("🧭 PathPilot AI")
st.caption("Discover your path. Bridge your gaps. Build your future.")


# ==================================================
# 2. DYNAMIC CAREER DATABASE
# ==================================================

ALL_DOMAINS = get_domains()
ALL_ROLES = get_roles()
ALL_SKILLS = get_all_skills()

CAREER_REQUIREMENTS = {}

for career_role in ALL_ROLES:
    details = get_role_details(career_role)

    CAREER_REQUIREMENTS[career_role] = {
        skill: 3
        for skill in details.get("skills", [])
    }


# ==================================================
# 3. MCQ QUESTION BANK
# ==================================================

QUESTION_BANK = [
    {
        "id": 1,
        "skill": "Python",
        "question": "Which Python data type is immutable?",
        "options": ["List", "Dictionary", "Tuple", "Set"],
        "answer": "Tuple",
        "explanation": "A tuple cannot be modified after creation."
    },
    {
        "id": 2,
        "skill": "Python",
        "question": "What is the output of len([10, 20, 30])?",
        "options": ["2", "3", "4", "30"],
        "answer": "3",
        "explanation": "The list contains three elements."
    },
    {
        "id": 3,
        "skill": "SQL",
        "question": "Which SQL command retrieves records?",
        "options": ["INSERT", "UPDATE", "SELECT", "DELETE"],
        "answer": "SELECT",
        "explanation": "SELECT retrieves data from a table."
    },
    {
        "id": 4,
        "skill": "SQL",
        "question": "Which clause filters grouped records?",
        "options": ["WHERE", "ORDER BY", "HAVING", "LIMIT"],
        "answer": "HAVING",
        "explanation": "HAVING filters groups created by GROUP BY."
    },
    {
        "id": 5,
        "skill": "Statistics",
        "question": "What is the median?",
        "options": [
            "Most frequent value",
            "Middle value in ordered data",
            "Sum of values",
            "Difference between maximum and minimum"
        ],
        "answer": "Middle value in ordered data",
        "explanation": "The median is the middle value after sorting."
    },
    {
        "id": 6,
        "skill": "Statistics",
        "question": "Which measure is most affected by extreme values?",
        "options": ["Median", "Mode", "Mean", "Quartile"],
        "answer": "Mean",
        "explanation": "Extreme values can pull the mean."
    },
    {
        "id": 7,
        "skill": "Pandas",
        "question": "Which function reads a CSV file in Pandas?",
        "options": [
            "pd.open_csv()",
            "pd.read_csv()",
            "pd.load_csv()",
            "pd.csv_read()"
        ],
        "answer": "pd.read_csv()",
        "explanation": "pd.read_csv() loads CSV data into a DataFrame."
    },
    {
        "id": 8,
        "skill": "Pandas",
        "question": "Which attribute returns DataFrame dimensions?",
        "options": [".size", ".shape", ".columns", ".index"],
        "answer": ".shape",
        "explanation": "shape returns the number of rows and columns."
    },
    {
        "id": 9,
        "skill": "Machine Learning",
        "question": "Which algorithm is commonly used for classification?",
        "options": [
            "Linear Regression",
            "Logistic Regression",
            "PCA",
            "Apriori"
        ],
        "answer": "Logistic Regression",
        "explanation": "Logistic Regression is commonly used for classification."
    },
    {
        "id": 10,
        "skill": "Machine Learning",
        "question": "What is overfitting?",
        "options": [
            "Poor performance on training data",
            "Memorising training data and generalising poorly",
            "Having no model parameters",
            "Using too little data"
        ],
        "answer": "Memorising training data and generalising poorly",
        "explanation": "An overfitted model performs poorly on unseen data."
    },
    {
        "id": 11,
        "skill": "Linear Algebra",
        "question": "What is the dimension of a matrix with 3 rows and 2 columns?",
        "options": ["2 × 3", "3 × 2", "3 × 3", "2 × 2"],
        "answer": "3 × 2",
        "explanation": "Matrix dimensions are rows × columns."
    },
    {
        "id": 12,
        "skill": "Linear Algebra",
        "question": "When can two matrices be multiplied?",
        "options": [
            "Both must be square",
            "Columns of first equal rows of second",
            "Both must have same dimensions",
            "Both must be diagonal"
        ],
        "answer": "Columns of first equal rows of second",
        "explanation": "The inner dimensions must match."
    },
    {
        "id": 13,
        "skill": "Generative AI",
        "question": "What is a main purpose of a Large Language Model?",
        "options": [
            "Store files",
            "Understand and generate language",
            "Manage hardware",
            "Create database tables"
        ],
        "answer": "Understand and generate language",
        "explanation": "LLMs process and generate human language."
    },
    {
        "id": 14,
        "skill": "Generative AI",
        "question": "What does RAG combine?",
        "options": [
            "Retrieval and generation",
            "Regression and graphs",
            "Robotics and gaming",
            "Ranking and grouping"
        ],
        "answer": "Retrieval and generation",
        "explanation": "RAG retrieves relevant information before generating a response."
    },
    {
        "id": 15,
        "skill": "Prompt Engineering",
        "question": "Which is generally the most effective prompt?",
        "options": [
            "Do something useful",
            "Explain Python",
            "Explain Python loops with two beginner-friendly examples",
            "Write anything"
        ],
        "answer": "Explain Python loops with two beginner-friendly examples",
        "explanation": "Specific instructions generally produce more relevant responses."
    },
    {
        "id": 16,
        "skill": "Embeddings",
        "question": "What do text embeddings represent?",
        "options": [
            "Text as numerical vectors",
            "Text as images",
            "Text as audio",
            "Text as database tables"
        ],
        "answer": "Text as numerical vectors",
        "explanation": "Embeddings represent text as numerical vectors."
    },
    {
        "id": 17,
        "skill": "HTML/CSS",
        "question": "Which HTML tag creates a hyperlink?",
        "options": ["<p>", "<a>", "<h1>", "<div>"],
        "answer": "<a>",
        "explanation": "The anchor tag creates hyperlinks."
    },
    {
        "id": 18,
        "skill": "JavaScript",
        "question": "Which keyword declares a block-scoped variable?",
        "options": ["var", "let", "define", "int"],
        "answer": "let",
        "explanation": "let declares a block-scoped variable."
    },
    {
        "id": 19,
        "skill": "Git",
        "question": "Which command records staged changes locally?",
        "options": ["git push", "git commit", "git clone", "git status"],
        "answer": "git commit",
        "explanation": "git commit records staged changes."
    },
    {
        "id": 20,
        "skill": "Linux",
        "question": "Which command lists files in a directory?",
        "options": ["cd", "ls", "pwd", "mkdir"],
        "answer": "ls",
        "explanation": "ls lists files and directories."
    },
    {
        "id": 21,
        "skill": "Networking",
        "question": "What does IP stand for?",
        "options": [
            "Internet Protocol",
            "Internal Program",
            "Information Process",
            "Integrated Platform"
        ],
        "answer": "Internet Protocol",
        "explanation": "IP stands for Internet Protocol."
    },
    {
        "id": 22,
        "skill": "Cybersecurity",
        "question": "What is phishing?",
        "options": [
            "A compression method",
            "A fraudulent attempt to obtain sensitive information",
            "A routing protocol",
            "A backup method"
        ],
        "answer": "A fraudulent attempt to obtain sensitive information",
        "explanation": "Phishing uses deceptive messages to steal information."
    },
    {
        "id": 23,
        "skill": "Cloud Computing",
        "question": "What does cloud computing provide?",
        "options": [
            "Computing resources over the internet",
            "Only offline storage",
            "Only desktop applications",
            "Physical keyboard access"
        ],
        "answer": "Computing resources over the internet",
        "explanation": "Cloud computing provides computing services over the internet."
    },
    {
        "id": 24,
        "skill": "UI/UX Design",
        "question": "What is the main focus of UX design?",
        "options": [
            "User experience and usability",
            "Only colour selection",
            "Server configuration",
            "Database indexing"
        ],
        "answer": "User experience and usability",
        "explanation": "UX focuses on making products useful and easy to use."
    },
    {
        "id": 25,
        "skill": "Figma",
        "question": "What is Figma primarily used for?",
        "options": [
            "Interface design and prototyping",
            "Database management",
            "Operating system development",
            "Network monitoring"
        ],
        "answer": "Interface design and prototyping",
        "explanation": "Figma is used for interface design and prototyping."
    },
    {
        "id": 26,
        "skill": "Excel",
        "question": "Which Excel function calculates an average?",
        "options": ["SUM()", "COUNT()", "AVERAGE()", "MAX()"],
        "answer": "AVERAGE()",
        "explanation": "AVERAGE() calculates the arithmetic mean."
    },
    {
        "id": 27,
        "skill": "Data Visualization",
        "question": "Which chart is useful for showing trends over time?",
        "options": ["Pie chart", "Line chart", "Doughnut chart", "Table"],
        "answer": "Line chart",
        "explanation": "Line charts show changes over time."
    },
    {
        "id": 28,
        "skill": "Data Structures",
        "question": "Which data structure follows LIFO?",
        "options": ["Queue", "Stack", "Tree", "Graph"],
        "answer": "Stack",
        "explanation": "A stack follows Last In, First Out."
    },
    {
        "id": 29,
        "skill": "Algorithms",
        "question": "What is binary search time complexity on sorted data?",
        "options": ["O(n)", "O(log n)", "O(n²)", "O(1)"],
        "answer": "O(log n)",
        "explanation": "Binary search halves the search space each step."
    }
]


# ==================================================
# 4. SHORT-ANSWER QUESTION BANK
# ==================================================

SHORT_ANSWER_BANK = {
    "Python": "Explain the difference between a list and a tuple in Python. Give one use case for each.",
    "SQL": "Explain the difference between WHERE and HAVING clauses with an example.",
    "Statistics": "Explain the difference between mean and median. When would you prefer the median?",
    "Pandas": "What is a Pandas DataFrame? Explain two operations you can perform on it.",
    "Machine Learning": "Explain the difference between supervised and unsupervised learning with examples.",
    "Linear Algebra": "What is a matrix, and why is matrix multiplication useful in machine learning?",
    "Generative AI": "What is a Large Language Model? Explain one limitation of LLMs.",
    "Prompt Engineering": "What makes a prompt effective? Explain using a simple example.",
    "Embeddings": "What are embeddings, and how can they help a semantic search system?",
    "RAG": "Explain the main steps in a Retrieval-Augmented Generation pipeline.",
    "HTML/CSS": "Explain the difference between HTML and CSS.",
    "JavaScript": "Explain the difference between let and const in JavaScript.",
    "Git": "Explain the difference between git commit and git push.",
    "Linux": "What is the purpose of a Linux terminal? Give two useful commands.",
    "Networking": "Explain the difference between an IP address and a domain name.",
    "Cybersecurity": "What is phishing, and how can a user identify a phishing attempt?",
    "Cloud Computing": "Explain cloud computing and give two examples of cloud services.",
    "UI/UX Design": "Explain the difference between UI design and UX design.",
    "Figma": "What is a component in Figma, and why is it useful?",
    "Excel": "Explain the use of sorting and filtering in Excel.",
    "Data Visualization": "How would you choose an appropriate chart for comparing categories?",
    "Data Structures": "Explain the difference between a stack and a queue.",
    "Algorithms": "Explain binary search and state the condition required to use it."
}


# ==================================================
# 5. ROLE-SPECIFIC MOCK INTERVIEW BANK
# ==================================================

INTERVIEW_BANK = {
    "AI/ML Engineer": [
        "Explain a machine learning project you have worked on. What problem did it solve?",
        "How would you handle missing values in a dataset?",
        "What is overfitting, and how would you reduce it?",
        "How would you explain model performance to a non-technical stakeholder?"
    ],
    "Generative AI Engineer": [
        "Explain how a RAG-based application works.",
        "What are embeddings, and why are they useful?",
        "How would you reduce hallucinations in an LLM application?",
        "Describe a GenAI project you have built and the challenges you faced."
    ],
    "Data Scientist": [
        "How would you approach a new dataset with many missing values?",
        "Explain the difference between classification and regression.",
        "How would you detect overfitting in a model?",
        "Describe how you would communicate an analytical finding to a business team."
    ],
    "Data Analyst": [
        "How would you investigate a sudden drop in monthly sales?",
        "Explain a SQL JOIN and give an example of when you would use it.",
        "How would you choose a chart for presenting business data?",
        "Describe how you would explain an insight to a non-technical manager."
    ],
    "Software Developer": [
        "Describe a software project you have built and your contribution.",
        "How would you debug a program that produces an unexpected result?",
        "Explain the difference between a stack and a queue.",
        "How would you approach learning an unfamiliar programming language?"
    ],
    "Web Developer": [
        "Explain how a browser loads and displays a web page.",
        "What is the difference between frontend and backend development?",
        "How would you make a website responsive?",
        "Describe a web project you have built."
    ],
    "Cybersecurity Analyst": [
        "How would you investigate a suspicious login attempt?",
        "What is phishing, and how would you reduce the risk?",
        "Why are logs important during security incident investigation?",
        "How would you explain a security risk to a non-technical user?"
    ],
    "Cloud Engineer": [
        "What problems does cloud computing solve?",
        "How would you investigate an application that is unavailable?",
        "Explain the purpose of cloud storage.",
        "What factors would you consider when deploying an application to the cloud?"
    ],
    "UI/UX Designer": [
        "How would you improve the usability of a confusing login screen?",
        "What is the purpose of a user persona?",
        "Explain your process from wireframe to prototype.",
        "How would you use user feedback to improve a design?"
    ]
}


# ==================================================
# 6. PROFILE AND CAREER FUNCTIONS
# ==================================================

def get_recommended_role(profile):
    role = profile.get("target_role")

    if role in CAREER_REQUIREMENTS:
        return role

    recommendations = recommend_careers(profile)

    return recommendations[0]["role"] if recommendations else None


def recommend_careers(profile):
    current_skills = profile.get("current_skills", {})
    interests = profile.get("interests", [])
    target_domain = profile.get("target_domain", "")

    recommendations = []

    for role in ALL_ROLES:
        details = get_role_details(role)
        required_skills = CAREER_REQUIREMENTS[role]

        total = len(required_skills)

        matched = sum(
            1 for skill in required_skills
            if skill in current_skills
        )

        skill_score = (
            matched / total * 65
            if total else 0
        )

        domain_score = 35 if (
            details["domain"] in interests
            or details["domain"] == target_domain
        ) else 0

        recommendations.append({
            "role": role,
            "domain": details["domain"],
            "score": round(skill_score + domain_score, 1),
            "matched": matched,
            "total": total
        })

    return sorted(
        recommendations,
        key=lambda item: item["score"],
        reverse=True
    )


def calculate_skill_gaps(profile):
    role = profile.get("target_role")

    if role not in CAREER_REQUIREMENTS:
        role = get_recommended_role(profile)

    if not role:
        return []

    current_skills = profile.get("current_skills", {})
    weak_skills = profile.get("assessment_weak_skills", [])

    results = []

    for skill, required in CAREER_REQUIREMENTS[role].items():
        current = current_skills.get(skill)

        if skill in weak_skills:
            status = "Needs practice"
            gap = max(1, required - (current or 1))

        elif current is None:
            status = "Not reported"
            gap = None

        elif current < required:
            status = "Skill gap"
            gap = required - current

        else:
            status = "Requirement met"
            gap = 0

        results.append({
            "skill": skill,
            "current": current,
            "required": required,
            "gap": gap,
            "status": status
        })

    priority = {
        "Needs practice": 0,
        "Skill gap": 1,
        "Not reported": 2,
        "Requirement met": 3
    }

    return sorted(
        results,
        key=lambda item: (
            priority[item["status"]],
            -(item["gap"] or 0)
        )
    )


def generate_learning_roadmap(profile):
    role = get_recommended_role(profile)

    if not role:
        return [], None

    gaps = calculate_skill_gaps({
        **profile,
        "target_role": role
    })

    skills = [
        item["skill"]
        for item in gaps
        if item["status"] != "Requirement met"
    ]

    if not skills:
        skills = list(CAREER_REQUIREMENTS[role])

    if not skills:
        return [], role

    details = get_role_details(role)
    projects = details.get("projects", [])

    weeks = profile["target_timeline_weeks"]
    hours = profile["learning_hours_per_week"]

    roadmap = []

    for week in range(1, weeks + 1):
        skill = skills[(week - 1) % len(skills)]

        activities = [
            "Learn fundamentals and understand core concepts.",
            "Solve exercises and practise important concepts.",
            "Build practical exercises or a mini project.",
            "Revise concepts and test your understanding."
        ]

        cycle = (week - 1) // len(skills)
        activity = activities[min(cycle, 3)]

        project = None

        if week == weeks and projects:
            activity = "Complete your final project and revise key concepts."
            project = projects[0]

        roadmap.append({
            "week": week,
            "skill": skill,
            "hours": hours,
            "activity": activity,
            "project": project
        })

    return roadmap, role


# ==================================================
# 7. GEMINI EVALUATION
# ==================================================

def get_gemini_api_key():
    try:
        key = st.secrets.get("GEMINI_API_KEY", "")
    except Exception:
        key = ""

    return key or os.getenv("GEMINI_API_KEY", "")


def evaluate_written_answers(mode, role, questions, answers):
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

    answer_items = []

    for index, question in enumerate(questions):
        answer_items.append({
            "question": question,
            "answer": answers[index]
        })

    prompt = f"""
You are an experienced technical interviewer and career assessor.

Assessment type: {mode}
Target role: {role}

Evaluate the candidate's answers fairly and constructively.

For every answer:
- Give a score from 0 to 10.
- Give concise, specific feedback.
- Identify strengths.
- Identify what the candidate should improve.
- Do not reward irrelevant or fabricated claims.
- Accept technically correct alternative explanations.
- If the answer is empty or says "I don't know", give an appropriate low score.
- Do not assume the candidate has experience they did not mention.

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

There must be exactly {len(questions)} evaluation objects,
in the same order as the supplied questions.

Candidate responses:
{json.dumps(answer_items, ensure_ascii=False)}
"""

    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt,
        config={
            "response_mime_type": "application/json"
        }
    )

    result = json.loads(response.text)

    evaluations = result.get("evaluations", [])

    if len(evaluations) != len(questions):
        raise ValueError(
            "The AI returned an unexpected number of evaluations. "
            "Please try submitting again."
        )

    for evaluation in evaluations:
        evaluation["score"] = max(
            0,
            min(10, float(evaluation.get("score", 0)))
        )

    result["average_score"] = round(
        sum(item["score"] for item in evaluations)
        / len(evaluations),
        1
    )

    return result


# ==================================================
# 8. PRACTICE ARENA HELPERS
# ==================================================

def get_mcq_questions(role):
    required_skills = set(
        CAREER_REQUIREMENTS.get(role, {}).keys()
    )

    skill_aliases = {
        "HTML/CSS": {"HTML", "CSS"},
        "UI/UX Design": {"UI/UX"}
    }

    questions = []

    for question in QUESTION_BANK:
        skill = question["skill"]

        if skill in required_skills:
            questions.append(question)

        elif skill in skill_aliases:
            if required_skills.intersection(skill_aliases[skill]):
                questions.append(question)

    return questions[:10]


def evaluate_mcqs(questions):
    correct = 0
    skill_results = {}

    for question in questions:
        selected = st.session_state.get(
            f"mcq_{question['id']}"
        )

        skill = question["skill"]

        if skill not in skill_results:
            skill_results[skill] = {
                "correct": 0,
                "total": 0
            }

        skill_results[skill]["total"] += 1

        if selected == question["answer"]:
            correct += 1
            skill_results[skill]["correct"] += 1

    total = len(questions)

    score = round(correct / total * 100) if total else 0

    weak_skills = []

    for skill, result in skill_results.items():
        percentage = (
            result["correct"] / result["total"] * 100
        )

        if percentage < 60:
            weak_skills.append(skill)

    return {
        "correct": correct,
        "total": total,
        "score": score,
        "weak_skills": weak_skills,
        "skill_results": skill_results
    }


def save_attempt(mode, role, score, weak_skills):
    attempt = {
        "date": datetime.now().strftime("%d-%m-%Y %H:%M"),
        "mode": mode,
        "role": role,
        "score": score,
        "weak_skills": weak_skills
    }

    if "practice_attempts" not in st.session_state:
        st.session_state["practice_attempts"] = []

    st.session_state["practice_attempts"].append(attempt)

    profile = st.session_state.get("student_profile") or {}

    existing = set(
        profile.get("assessment_weak_skills", [])
    )

    existing.update(weak_skills)

    profile["assessment_weak_skills"] = sorted(existing)

    st.session_state["student_profile"] = profile

    save_profile(profile)

    if profile.get("student_id"):
        save_assessment(profile["student_id"], attempt)


def display_written_result(result):
    st.subheader("Assessment Feedback")

    col1, col2 = st.columns(2)

    col1.metric(
        "Average Score",
        f"{result['average_score']}/10"
    )

    col2.metric(
        "Questions Evaluated",
        len(result["evaluations"])
    )

    st.progress(
        min(result["average_score"] / 10, 1.0)
    )

    st.write("### Overall Feedback")
    st.write(result.get("overall_feedback", ""))

    for index, evaluation in enumerate(
        result["evaluations"],
        start=1
    ):
        with st.expander(
            f"Answer {index} — {evaluation['score']}/10",
            expanded=True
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


# ==================================================
# 9. INITIAL SESSION STATE
# ==================================================

if "practice_attempts" not in st.session_state:
    st.session_state["practice_attempts"] = []

if "student_profile" not in st.session_state:
    st.session_state["student_profile"] = get_latest_profile()


# ==================================================
# 10. PROFILE ONBOARDING
# ==================================================

st.header("👤 Student Profile")

with st.expander(
    "Create or update your profile",
    expanded=st.session_state["student_profile"] is None
):

    previous_profile = (
        st.session_state.get("student_profile") or {}
    )

    domain_options = ["Not sure yet"] + ALL_DOMAINS

    previous_domain = previous_profile.get(
        "target_domain",
        "Not sure yet"
    )

    domain_index = (
        domain_options.index(previous_domain)
        if previous_domain in domain_options
        else 0
    )

    target_domain = st.selectbox(
        "Preferred Career Domain",
        domain_options,
        index=domain_index
    )

    available_roles = (
        get_roles(target_domain)
        if target_domain != "Not sure yet"
        else ALL_ROLES
    )

    role_options = ["Not sure yet"] + available_roles

    previous_role = previous_profile.get(
        "target_role",
        "Not sure yet"
    )

    role_index = (
        role_options.index(previous_role)
        if previous_role in role_options
        else 0
    )

    with st.form("profile_form"):

        name = st.text_input(
            "Your Name",
            value=previous_profile.get("name", "")
        )

        degree_options = [
            "B.Tech", "B.E.", "B.Sc.", "BCA",
            "MCA", "M.Tech", "Other"
        ]

        previous_degree = previous_profile.get(
            "degree",
            "B.Tech"
        )

        degree = st.selectbox(
            "Degree",
            degree_options,
            index=(
                degree_options.index(previous_degree)
                if previous_degree in degree_options
                else 0
            )
        )

        branch = st.text_input(
            "Branch / Specialisation",
            value=previous_profile.get("branch", "")
        )

        year_options = [
            "1st Year", "2nd Year", "3rd Year",
            "4th Year", "Graduate"
        ]

        previous_year = previous_profile.get(
            "year",
            "1st Year"
        )

        year = st.selectbox(
            "Current Year",
            year_options,
            index=(
                year_options.index(previous_year)
                if previous_year in year_options
                else 0
            )
        )

        interests = st.multiselect(
            "Career Interests",
            ALL_DOMAINS,
            default=[
                item
                for item in previous_profile.get("interests", [])
                if item in ALL_DOMAINS
            ]
        )

        target_role = st.selectbox(
            "Target Career Role",
            role_options,
            index=role_index
        )

        st.write("### Current Skills")

        previous_skills = previous_profile.get(
            "current_skills",
            {}
        )

        selected_skills = st.multiselect(
            "Select skills you currently know",
            ALL_SKILLS,
            default=[
                skill
                for skill in previous_skills
                if skill in ALL_SKILLS
            ]
        )

        skill_levels = {}

        for skill in selected_skills:
            previous_level = previous_skills.get(skill, 2)

            skill_levels[skill] = st.slider(
                f"{skill} proficiency",
                1,
                5,
                int(previous_level),
                key=f"profile_{skill}"
            )

        st.caption(
            "1 = Beginner | 2 = Basic | 3 = Intermediate | "
            "4 = Advanced | 5 = Strong"
        )

        experience = st.text_area(
            "Experience / Internships",
            value=previous_profile.get("experience", "")
        )

        projects = st.text_area(
            "Projects completed",
            value=previous_profile.get("projects", "")
        )

        certifications = st.text_area(
            "Certifications",
            value=previous_profile.get("certifications", "")
        )

        previous_hours = previous_profile.get(
            "learning_hours_per_week",
            10
        )

        learning_hours = st.slider(
            "Available learning hours per week",
            1,
            40,
            min(40, max(1, int(previous_hours)))
        )

        timeline_options = [4, 8, 12, 16, 24, 36, 52]

        previous_timeline = previous_profile.get(
            "target_timeline_weeks",
            12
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
            format_func=lambda value: f"{value} weeks"
        )

        preference_options = [
            "Project-based learning",
            "Video tutorials",
            "Documentation",
            "Practical exercises",
            "Quizzes",
            "Online courses"
        ]

        preferences = st.multiselect(
            "Preferred learning methods",
            preference_options,
            default=[
                item
                for item in previous_profile.get(
                    "learning_preferences", []
                )
                if item in preference_options
            ]
        )

        constraints = st.text_area(
            "Learning constraints",
            value=previous_profile.get("constraints", "")
        )

        profile_submitted = st.form_submit_button(
            "Save My Profile",
            type="primary",
            use_container_width=True
        )

    if profile_submitted:

        if not name.strip():
            st.error("Please enter your name.")

        elif not branch.strip():
            st.error("Please enter your branch.")

        elif not interests:
            st.error("Please select at least one career interest.")

        else:

            previous_profile = (
                st.session_state.get("student_profile") or {}
            )

            profile = {
                "student_id": previous_profile.get("student_id"),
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
                "assessment_weak_skills": previous_profile.get(
                    "assessment_weak_skills",
                    []
                )
            }

            save_profile(profile)

            st.session_state["student_profile"] = profile

            st.success("Profile saved successfully!")

            st.rerun()


# ==================================================
# 11. MAIN APPLICATION
# ==================================================

profile = st.session_state.get("student_profile")

if profile:

    role = get_recommended_role(profile)

    st.divider()

    st.header(f"Welcome, {profile['name']}! 👋")

    tabs = st.tabs([
        "🏠 Dashboard",
        "📊 Skill Analysis",
        "🗺️ Roadmap",
        "🎯 Practice Arena",
        "📈 Progress"
    ])


    # ----------------------------------------------
    # DASHBOARD
    # ----------------------------------------------

    with tabs[0]:

        st.subheader("Your Career Dashboard")

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Target Role",
            role or "Not selected"
        )

        c2.metric(
            "Learning Hours / Week",
            f"{profile['learning_hours_per_week']} hrs"
        )

        c3.metric(
            "Learning Timeline",
            f"{profile['target_timeline_weeks']} weeks"
        )

        st.write("### Your Profile")

        st.write(f"**Degree:** {profile['degree']}")
        st.write(f"**Branch:** {profile['branch']}")
        st.write(f"**Year:** {profile['year']}")

        st.write(
            "**Interests:** "
            + ", ".join(profile["interests"])
        )

        st.write(
            "**Reported Skills:** "
            + (
                ", ".join(profile["current_skills"].keys())
                if profile["current_skills"]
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


    # ----------------------------------------------
    # SKILL ANALYSIS
    # ----------------------------------------------

    with tabs[1]:

        st.subheader("Your Skill Gap Analysis")

        gaps = calculate_skill_gaps(profile)

        if not gaps:
            st.info("No skill requirements are available for this role.")

        for item in gaps:

            st.write(f"**{item['skill']}**")

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "Your Level",
                item["current"]
                if item["current"] is not None
                else "Not reported"
            )

            c2.metric(
                "Required Level",
                item["required"]
            )

            c3.write(
                f"**Status:** {item['status']}"
            )

            if item["current"] is not None:
                st.progress(
                    min(item["current"] / item["required"], 1.0)
                )

            if item["status"] == "Needs practice":
                st.warning(
                    "Assessment results indicate this skill needs practice."
                )

            elif item["status"] == "Skill gap":
                st.info(
                    f"Improve by approximately {item['gap']} level(s)."
                )

            elif item["status"] == "Requirement met":
                st.success("Initial skill requirement met.")

            else:
                st.caption(
                    "Current proficiency has not been reported."
                )

            st.divider()


    # ----------------------------------------------
    # ROADMAP
    # ----------------------------------------------

    with tabs[2]:

        st.subheader("Your Personalised Learning Roadmap")

        roadmap, roadmap_role = generate_learning_roadmap(profile)

        if roadmap:

            st.success(f"Learning path: {roadmap_role}")

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "Duration",
                f"{len(roadmap)} weeks"
            )

            c2.metric(
                "Hours / Week",
                f"{profile['learning_hours_per_week']} hrs"
            )

            c3.metric(
                "Total Hours",
                f"{len(roadmap) * profile['learning_hours_per_week']} hrs"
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
            st.warning("A roadmap could not be generated.")


    # ----------------------------------------------
    # PRACTICE ARENA
    # ----------------------------------------------

    with tabs[3]:

        st.subheader("🎯 Practice Arena")

        st.write(
            "Test your knowledge with objective questions, "
            "written answers and role-specific mock interviews."
        )

        st.info(
            "MCQs are scored locally. Written assessments use one "
            "Gemini evaluation request after you submit all answers."
        )

        practice_tabs = st.tabs([
            "MCQ Test",
            "Short Answers",
            "Mock Interview"
        ])


        # ==========================================
        # MCQ TEST
        # ==========================================

        with practice_tabs[0]:

            st.write(f"**Assessment Role:** {role}")

            questions = get_mcq_questions(role)

            if not questions:

                st.warning(
                    "MCQs are not yet available for this role. "
                    "You can use Short Answers and Mock Interview meanwhile."
                )

            else:

                with st.form("mcq_form"):

                    for number, question in enumerate(questions, 1):

                        st.write(
                            f"**Q{number}. {question['question']}**"
                        )

                        st.caption(
                            f"Skill: {question['skill']}"
                        )

                        st.radio(
                            "Choose your answer",
                            question["options"],
                            index=None,
                            key=f"mcq_{question['id']}"
                        )

                        st.divider()

                    submit_mcq = st.form_submit_button(
                        "Submit MCQ Test",
                        type="primary",
                        use_container_width=True
                    )

                if submit_mcq:

                    unanswered = [
                        q for q in questions
                        if st.session_state.get(
                            f"mcq_{q['id']}"
                        ) is None
                    ]

                    if unanswered:

                        st.warning(
                            f"Please answer all {len(questions)} questions."
                        )

                    else:

                        result = evaluate_mcqs(questions)

                        save_attempt(
                            "MCQ",
                            role,
                            result["score"],
                            result["weak_skills"]
                        )

                        st.session_state["latest_mcq_result"] = result

                        st.rerun()

                if "latest_mcq_result" in st.session_state:

                    result = st.session_state["latest_mcq_result"]

                    st.divider()

                    st.subheader("MCQ Result")

                    c1, c2, c3 = st.columns(3)

                    c1.metric(
                        "Score",
                        f"{result['score']}%"
                    )

                    c2.metric(
                        "Correct",
                        f"{result['correct']}/{result['total']}"
                    )

                    c3.metric(
                        "Incorrect",
                        result["total"] - result["correct"]
                    )

                    st.progress(result["score"] / 100)

                    st.write("### Skill-wise Performance")

                    for skill, data in result["skill_results"].items():

                        percent = round(
                            data["correct"] / data["total"] * 100
                        )

                        st.write(
                            f"**{skill}:** {data['correct']}/"
                            f"{data['total']} ({percent}%)"
                        )

                    if result["weak_skills"]:

                        st.write("### Skills to Improve")

                        for skill in result["weak_skills"]:
                            st.warning(skill)

                    st.write("### Answer Review")

                    for number, question in enumerate(questions, 1):

                        selected = st.session_state.get(
                            f"mcq_{question['id']}"
                        )

                        st.write(
                            f"**Q{number}. {question['question']}**"
                        )

                        st.write(f"Your answer: {selected}")

                        st.write(
                            f"Correct answer: {question['answer']}"
                        )

                        st.caption(question["explanation"])

                        if selected == question["answer"]:
                            st.success("Correct")
                        else:
                            st.error("Incorrect")


        # ==========================================
        # SHORT ANSWERS
        # ==========================================

        with practice_tabs[1]:

            st.write(f"**Assessment Role:** {role}")

            role_skills = list(
                CAREER_REQUIREMENTS.get(role, {}).keys()
            )

            # Select up to 5 questions for the selected role.
            short_questions = [
                (
                    skill,
                    SHORT_ANSWER_BANK.get(
                        skill,
                        f"Explain the fundamentals of {skill}. "
                        f"Describe its applications and importance "
                        f"for a {role}."
                    )
                )
                for skill in role_skills
            ][:5]

            # Add general questions if the role has fewer than 5 skills.
            extra_questions = [
                (
                    "Problem Solving",
                    f"Describe how you would solve a challenging "
                    f"problem related to the role of {role}."
                ),
                (
                    "Practical Application",
                    f"Give a practical example of how a {role} "
                    f"uses technical knowledge to solve a real-world problem."
                ),
                (
                    "Project Understanding",
                    f"Describe a project you would build to demonstrate "
                    f"your skills as a {role}."
                ),
                (
                    "Industry Knowledge",
                    f"What important technologies and skills should "
                    f"a beginner learn to become a {role}?"
                ),
                (
                    "Learning Approach",
                    f"How would you approach learning an unfamiliar "
                    f"technology required for a {role}?"
                )
            ]

            for item in extra_questions:
                if len(short_questions) >= 5:
                    break

                short_questions.append(item)

            st.write(
                "Answer the following questions in your own words. "
                "Explain concepts clearly and include examples."
            )

            st.caption(
                "You will answer 5 questions. Gemini evaluates all "
                "your answers together in one API request."
            )

            if not short_questions:

                st.warning(
                    "No short-answer questions are available."
                )

            else:

                with st.form("short_answer_form"):

                    short_answers = []

                    for number, (skill, question) in enumerate(
                        short_questions,
                        1
                    ):

                        st.write(f"**Q{number}. {question}**")

                        st.caption(f"Skill: {skill}")

                        answer = st.text_area(
                            "Your answer",
                            height=180,
                            key=f"short_{role}_{number}"
                        )

                        short_answers.append(answer)

                        st.divider()

                    submit_short = st.form_submit_button(
                        "Submit Short Answers for Evaluation",
                        type="primary",
                        use_container_width=True
                    )

                if submit_short:

                    if any(
                        not answer.strip()
                        for answer in short_answers
                    ):

                        st.warning("Please answer every question.")

                    else:

                        with st.spinner(
                            "Gemini is evaluating your answers..."
                        ):

                            try:

                                result = evaluate_written_answers(
                                    "Short-answer assessment",
                                    role,
                                    [
                                        question
                                        for skill, question in short_questions
                                    ],
                                    short_answers
                                )

                                weak = result.get("weak_areas", [])

                                save_attempt(
                                    "Short Answer",
                                    role,
                                    round(result["average_score"] * 10),
                                    weak
                                )

                                st.session_state[
                                    "latest_short_result"
                                ] = result

                                st.session_state[
                                    "latest_short_questions"
                                ] = short_questions

                                st.rerun()

                            except Exception as error:

                                st.error(
                                    f"Evaluation failed: {error}"
                                )

                if "latest_short_result" in st.session_state:

                    display_written_result(
                        st.session_state["latest_short_result"]
                    )


        # ==========================================
        # MOCK INTERVIEW
        # ==========================================

        with practice_tabs[2]:

            st.write(f"**Interview Role:** {role}")

            # Start with existing role-specific questions.
            interview_questions = INTERVIEW_BANK.get(
                role, []
            ).copy()

            role_skills = list(
                CAREER_REQUIREMENTS.get(role, {}).keys()
            )

            # Add questions based on required role skills.
            for skill in role_skills:

                if len(interview_questions) >= 5:
                    break

                interview_questions.append(
                    f"Explain your knowledge of {skill}. "
                    f"How would you apply it in a real-world "
                    f"{role} project?"
                )

            # Add general interview questions if needed.
            extra_interview_questions = [
                f"Describe a challenging problem you might face "
                f"as a {role} and how you would solve it.",

                f"What would you do if you were assigned a task "
                f"involving an unfamiliar technology in your role "
                f"as a {role}?"
            ]

            for question in extra_interview_questions:

                if len(interview_questions) >= 5:
                    break

                interview_questions.append(question)

            interview_questions = interview_questions[:5]

            st.write(
                "Answer as if you are speaking to an interviewer. "
                "Use examples from your projects or learning experience."
            )

            st.caption(
                "This is a text-based mock interview with 5 questions. "
                "Voice and video interviews are not included yet."
            )

            if interview_questions:

                with st.form("mock_interview_form"):

                    interview_answers = []

                    for number, question in enumerate(
                        interview_questions,
                        1
                    ):

                        st.write(
                            f"**Question {number}: {question}**"
                        )

                        answer = st.text_area(
                            "Your response",
                            height=200,
                            key=f"interview_{role}_{number}"
                        )

                        interview_answers.append(answer)

                        st.divider()

                    submit_interview = st.form_submit_button(
                        "Finish Interview and Get Feedback",
                        type="primary",
                        use_container_width=True
                    )

                if submit_interview:

                    if any(
                        not answer.strip()
                        for answer in interview_answers
                    ):

                        st.warning(
                            "Please answer all interview questions."
                        )

                    else:

                        with st.spinner(
                            "Your interviewer is reviewing all responses..."
                        ):

                            try:

                                result = evaluate_written_answers(
                                    "Mock interview",
                                    role,
                                    interview_questions,
                                    interview_answers
                                )

                                save_attempt(
                                    "Mock Interview",
                                    role,
                                    round(result["average_score"] * 10),
                                    result.get("weak_areas", [])
                                )

                                st.session_state[
                                    "latest_interview_result"
                                ] = result

                                st.rerun()

                            except Exception as error:

                                st.error(
                                    f"Interview evaluation failed: {error}"
                                )

                if "latest_interview_result" in st.session_state:

                    display_written_result(
                        st.session_state["latest_interview_result"]
                    )


    # ----------------------------------------------
    # PROGRESS
    # ----------------------------------------------

    with tabs[4]:

        st.subheader("Your Learning Progress")

        student_id = profile.get("student_id")

        attempts = get_assessments(student_id)

        if not attempts:

            st.info(
                "Complete an assessment to start tracking your progress."
            )

        else:

            average = round(
                sum(item["score"] for item in attempts) / len(attempts),
                1
            )

            best = max(
                item["score"] for item in attempts
            )

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "Total Attempts",
                len(attempts)
            )

            c2.metric(
                "Average Score",
                f"{average}%"
            )

            c3.metric(
                "Best Score",
                f"{best}%"
            )

            st.divider()

            st.subheader("Assessment History")

            st.dataframe(
                [
                    {
                        "Date": item["date"],
                        "Assessment": item["mode"],
                        "Role": item["role"],
                        "Score": f"{item['score']}%",
                        "Weak Areas": (
                            ", ".join(item["weak_skills"])
                            if item["weak_skills"]
                            else "None"
                        )
                    }
                    for item in attempts
                ],
                use_container_width=True,
                hide_index=True
            )

            st.subheader("Score Trend")

            st.line_chart({
                "Score (%)": [
                    item["score"] for item in attempts
                ]
            })

            latest = attempts[-1]

            st.write(
                f"**Latest assessment:** {latest['mode']}"
            )

            st.write(
                "**Latest weak areas:** "
                + (
                    ", ".join(latest["weak_skills"])
                    if latest["weak_skills"]
                    else "None"
                )
            )

            st.caption(
                "Assessment history is saved in the local SQLite database."
            )

else:

    st.info(
        "Create your student profile to access your career dashboard, "
        "skill analysis, roadmap and Practice Arena."
    )


# ==================================================
# 12. FOOTER
# ==================================================

st.divider()

st.caption(
    "PathPilot AI | Discover your path. Bridge your gaps. Build your future."
)
