import streamlit as st
from datetime import datetime


import streamlit as st
import os
import json
from datetime import datetime

try:
    from google import genai
except ImportError:
    genai = None


# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="PathPilot AI",
    page_icon="🧭",
    layout="wide"
)

st.title("🧭 PathPilot AI")
st.caption("Discover your path. Bridge your gaps. Build your future.")


# ==================================================
# 2. CAREER REQUIREMENTS
# ==================================================

CAREER_REQUIREMENTS = {
    "AI/ML Engineer": {
        "Python": 4, "Statistics": 4, "Linear Algebra": 3,
        "NumPy": 4, "Pandas": 4, "Machine Learning": 4
    },
    "Generative AI Engineer": {
        "Python": 4, "Machine Learning": 3, "Generative AI": 4,
        "Prompt Engineering": 4, "Embeddings": 3, "RAG": 4
    },
    "Data Scientist": {
        "Python": 4, "Statistics": 4, "SQL": 3,
        "Pandas": 4, "NumPy": 3, "Machine Learning": 4
    },
    "Data Analyst": {
        "SQL": 4, "Python": 3, "Excel": 4,
        "Statistics": 3, "Pandas": 3, "Data Visualization": 4
    },
    "Software Developer": {
        "Python": 3, "Java": 3, "Data Structures": 4,
        "Algorithms": 4, "SQL": 3, "Git": 3
    },
    "Web Developer": {
        "HTML/CSS": 4, "JavaScript": 4, "Python": 3,
        "SQL": 3, "Git": 3
    },
    "Cybersecurity Analyst": {
        "Networking": 4, "Linux": 4, "Cybersecurity": 4,
        "Python": 3, "SQL": 2
    },
    "Cloud Engineer": {
        "Linux": 4, "Networking": 4, "Cloud Computing": 4,
        "Python": 3, "Git": 3
    },
    "UI/UX Designer": {
        "UI/UX Design": 4, "Figma": 4,
        "Design": 4, "Prototyping": 4
    }
}

INTEREST_MAPPING = {
    "Artificial Intelligence / Machine Learning":
        ["AI/ML Engineer", "Data Scientist"],
    "Generative AI":
        ["Generative AI Engineer", "AI/ML Engineer"],
    "Data Science":
        ["Data Scientist", "Data Analyst"],
    "Web Development":
        ["Web Developer", "Software Developer"],
    "Cybersecurity":
        ["Cybersecurity Analyst"],
    "Cloud Computing / DevOps":
        ["Cloud Engineer"],
    "UI/UX Design":
        ["UI/UX Designer"]
}

ALL_SKILLS = sorted({
    skill
    for requirements in CAREER_REQUIREMENTS.values()
    for skill in requirements
} | {
    "Excel", "Data Visualization", "HTML/CSS", "JavaScript",
    "Git", "Linux", "Networking", "Cybersecurity",
    "Cloud Computing", "UI/UX Design", "Figma",
    "Design", "Prototyping", "Prompt Engineering",
    "Embeddings", "RAG", "Generative AI"
})


# ==================================================
# 3. MCQ QUESTION BANK
# ==================================================

QUESTION_BANK = [
    {
        "id": 1, "skill": "Python",
        "question": "Which Python data type is immutable?",
        "options": ["List", "Dictionary", "Tuple", "Set"],
        "answer": "Tuple",
        "explanation": "A tuple cannot be modified after creation."
    },
    {
        "id": 2, "skill": "Python",
        "question": "What is the output of len([10, 20, 30])?",
        "options": ["2", "3", "4", "30"],
        "answer": "3",
        "explanation": "The list contains three elements."
    },
    {
        "id": 3, "skill": "SQL",
        "question": "Which SQL command retrieves records?",
        "options": ["INSERT", "UPDATE", "SELECT", "DELETE"],
        "answer": "SELECT",
        "explanation": "SELECT retrieves data from a table."
    },
    {
        "id": 4, "skill": "SQL",
        "question": "Which clause filters grouped records?",
        "options": ["WHERE", "ORDER BY", "HAVING", "LIMIT"],
        "answer": "HAVING",
        "explanation": "HAVING filters groups created by GROUP BY."
    },
    {
        "id": 5, "skill": "Statistics",
        "question": "What is the median?",
        "options": [
            "Most frequent value", "Middle value in ordered data",
            "Sum of values", "Difference between maximum and minimum"
        ],
        "answer": "Middle value in ordered data",
        "explanation": "The median is the middle value after sorting."
    },
    {
        "id": 6, "skill": "Statistics",
        "question": "Which measure is most affected by extreme values?",
        "options": ["Median", "Mode", "Mean", "Quartile"],
        "answer": "Mean",
        "explanation": "Extreme values can pull the mean."
    },
    {
        "id": 7, "skill": "Pandas",
        "question": "Which function reads a CSV file in Pandas?",
        "options": [
            "pd.open_csv()", "pd.read_csv()",
            "pd.load_csv()", "pd.csv_read()"
        ],
        "answer": "pd.read_csv()",
        "explanation": "pd.read_csv() loads CSV data into a DataFrame."
    },
    {
        "id": 8, "skill": "Pandas",
        "question": "Which attribute returns DataFrame dimensions?",
        "options": [".size", ".shape", ".columns", ".index"],
        "answer": ".shape",
        "explanation": "shape returns the number of rows and columns."
    },
    {
        "id": 9, "skill": "Machine Learning",
        "question": "Which algorithm is commonly used for classification?",
        "options": [
            "Linear Regression", "Logistic Regression",
            "PCA", "Apriori"
        ],
        "answer": "Logistic Regression",
        "explanation": "Logistic Regression is commonly used for classification."
    },
    {
        "id": 10, "skill": "Machine Learning",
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
        "id": 11, "skill": "Linear Algebra",
        "question": "What is the dimension of a matrix with 3 rows and 2 columns?",
        "options": ["2 × 3", "3 × 2", "3 × 3", "2 × 2"],
        "answer": "3 × 2",
        "explanation": "Matrix dimensions are rows × columns."
    },
    {
        "id": 12, "skill": "Linear Algebra",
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
        "id": 13, "skill": "Generative AI",
        "question": "What is a main purpose of a Large Language Model?",
        "options": [
            "Store files", "Understand and generate language",
            "Manage hardware", "Create database tables"
        ],
        "answer": "Understand and generate language",
        "explanation": "LLMs process and generate human language."
    },
    {
        "id": 14, "skill": "Generative AI",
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
        "id": 15, "skill": "Prompt Engineering",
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
        "id": 16, "skill": "Embeddings",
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
        "id": 17, "skill": "HTML/CSS",
        "question": "Which HTML tag creates a hyperlink?",
        "options": ["<p>", "<a>", "<h1>", "<div>"],
        "answer": "<a>",
        "explanation": "The anchor tag creates hyperlinks."
    },
    {
        "id": 18, "skill": "JavaScript",
        "question": "Which keyword declares a block-scoped variable?",
        "options": ["var", "let", "define", "int"],
        "answer": "let",
        "explanation": "let declares a block-scoped variable."
    },
    {
        "id": 19, "skill": "Git",
        "question": "Which command records staged changes locally?",
        "options": ["git push", "git commit", "git clone", "git status"],
        "answer": "git commit",
        "explanation": "git commit records staged changes."
    },
    {
        "id": 20, "skill": "Linux",
        "question": "Which command lists files in a directory?",
        "options": ["cd", "ls", "pwd", "mkdir"],
        "answer": "ls",
        "explanation": "ls lists files and directories."
    },
    {
        "id": 21, "skill": "Networking",
        "question": "What does IP stand for?",
        "options": [
            "Internet Protocol", "Internal Program",
            "Information Process", "Integrated Platform"
        ],
        "answer": "Internet Protocol",
        "explanation": "IP stands for Internet Protocol."
    },
    {
        "id": 22, "skill": "Cybersecurity",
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
        "id": 23, "skill": "Cloud Computing",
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
        "id": 24, "skill": "UI/UX Design",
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
        "id": 25, "skill": "Figma",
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
        "id": 26, "skill": "Excel",
        "question": "Which Excel function calculates an average?",
        "options": ["SUM()", "COUNT()", "AVERAGE()", "MAX()"],
        "answer": "AVERAGE()",
        "explanation": "AVERAGE() calculates the arithmetic mean."
    },
    {
        "id": 27, "skill": "Data Visualization",
        "question": "Which chart is useful for showing trends over time?",
        "options": ["Pie chart", "Line chart", "Doughnut chart", "Table"],
        "answer": "Line chart",
        "explanation": "Line charts show changes over time."
    },
    {
        "id": 28, "skill": "Data Structures",
        "question": "Which data structure follows LIFO?",
        "options": ["Queue", "Stack", "Tree", "Graph"],
        "answer": "Stack",
        "explanation": "A stack follows Last In, First Out."
    },
    {
        "id": 29, "skill": "Algorithms",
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

    interest_roles = []

    for interest in interests:
        interest_roles.extend(INTEREST_MAPPING.get(interest, []))

    recommendations = []

    for role, required_skills in CAREER_REQUIREMENTS.items():
        matched = sum(
            1 for skill in required_skills
            if skill in current_skills
        )

        skill_score = matched / len(required_skills) * 65
        interest_score = 35 if role in interest_roles else 0

        recommendations.append({
            "role": role,
            "score": round(skill_score + interest_score, 1),
            "matched": matched,
            "total": len(required_skills)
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
        item["skill"] for item in gaps
        if item["status"] != "Requirement met"
    ]

    if not skills:
        skills = list(CAREER_REQUIREMENTS[role])

    weeks = profile["target_timeline_weeks"]
    hours = profile["learning_hours_per_week"]

    project_ideas = {
        "AI/ML Engineer": "Build a machine learning prediction project.",
        "Generative AI Engineer": "Build a RAG-based question-answering application.",
        "Data Scientist": "Build an end-to-end data analysis and prediction project.",
        "Data Analyst": "Create an interactive data analysis dashboard.",
        "Software Developer": "Build a functional software application.",
        "Web Developer": "Build and deploy a responsive website.",
        "Cybersecurity Analyst": "Create a basic security analysis lab project.",
        "Cloud Engineer": "Deploy a simple application using cloud services.",
        "UI/UX Designer": "Design a complete application prototype in Figma."
    }

    roadmap = []

    for week in range(1, weeks + 1):
        skill = skills[(week - 1) % len(skills)]
        cycle = (week - 1) // len(skills)

        activities = [
            "Learn fundamentals and understand core concepts.",
            "Solve exercises and practise important concepts.",
            "Build small practical exercises or mini projects.",
            "Revise concepts and test your understanding."
        ]

        activity = activities[min(cycle, 3)]

        project = None

        if week == weeks:
            activity = "Complete your final project and revise key concepts."
            project = project_ideas[role]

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
    """
    Evaluates all answers in one Gemini request.
    No request is made per question.
    """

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
    required_skills = CAREER_REQUIREMENTS.get(role, {})

    questions = [
        q for q in QUESTION_BANK
        if q["skill"] in required_skills
    ]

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
        percentage = result["correct"] / result["total"] * 100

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

    profile = st.session_state.get("student_profile", {})

    existing = set(profile.get("assessment_weak_skills", []))
    existing.update(weak_skills)

    profile["assessment_weak_skills"] = sorted(existing)

    st.session_state["student_profile"] = profile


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
    st.session_state["student_profile"] = None


# ==================================================
# 10. PROFILE ONBOARDING
# ==================================================

st.header("👤 Student Profile")

with st.expander(
    "Create or update your profile",
    expanded=st.session_state["student_profile"] is None
):
    with st.form("profile_form"):

        name = st.text_input("Your Name")

        degree = st.selectbox(
            "Degree",
            ["B.Tech", "B.E.", "B.Sc.", "BCA", "MCA", "M.Tech", "Other"]
        )

        branch = st.text_input("Branch / Specialisation")

        year = st.selectbox(
            "Current Year",
            ["1st Year", "2nd Year", "3rd Year", "4th Year", "Graduate"]
        )

        interests = st.multiselect(
            "Career Interests",
            list(INTEREST_MAPPING.keys())
        )

        target_role = st.selectbox(
            "Target Career Role",
            [
                "Not sure yet",
                *CAREER_REQUIREMENTS.keys(),
                "Other"
            ]
        )

        custom_role = ""

        if target_role == "Other":
            custom_role = st.text_input("Enter your target role")

        st.write("### Current Skills")

        selected_skills = st.multiselect(
            "Select skills you currently know",
            ALL_SKILLS
        )

        skill_levels = {}

        for skill in selected_skills:
            skill_levels[skill] = st.slider(
                f"{skill} proficiency",
                1, 5, 2,
                key=f"profile_{skill}"
            )

        st.caption(
            "1 = Beginner | 2 = Basic | 3 = Intermediate | "
            "4 = Advanced | 5 = Strong"
        )

        experience = st.text_area("Experience / Internships")
        projects = st.text_area("Projects completed")
        certifications = st.text_area("Certifications")

        learning_hours = st.slider(
            "Available learning hours per week",
            1, 40, 10
        )

        timeline = st.selectbox(
            "Target learning timeline",
            [4, 8, 12, 16, 24, 36, 52],
            index=2,
            format_func=lambda value: f"{value} weeks"
        )

        preferences = st.multiselect(
            "Preferred learning methods",
            [
                "Project-based learning",
                "Video tutorials",
                "Documentation",
                "Practical exercises",
                "Quizzes",
                "Online courses"
            ]
        )

        constraints = st.text_area("Learning constraints")

        save_profile = st.form_submit_button(
            "Save My Profile",
            type="primary",
            use_container_width=True
        )

    if save_profile:
        if not name.strip():
            st.error("Please enter your name.")
        elif not branch.strip():
            st.error("Please enter your branch.")
        elif not interests:
            st.error("Please select at least one career interest.")
        elif target_role == "Other" and not custom_role.strip():
            st.error("Please enter your target role.")
        else:
            profile = {
                "name": name.strip(),
                "degree": degree,
                "branch": branch.strip(),
                "year": year,
                "interests": interests,
                "target_role": (
                    custom_role.strip()
                    if target_role == "Other"
                    else target_role
                ),
                "current_skills": skill_levels,
                "experience": experience,
                "projects": projects,
                "certifications": certifications,
                "learning_hours_per_week": learning_hours,
                "target_timeline_weeks": timeline,
                "learning_preferences": preferences,
                "constraints": constraints,
                "assessment_weak_skills": []
            }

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

        c1.metric("Target Role", role or "Not selected")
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
            "**Interests:** " + ", ".join(profile["interests"])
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
            st.progress(min(item["score"] / 100, 1.0))
            st.caption(
                f"Reported skills: {item['matched']} of {item['total']}"
            )

    # ----------------------------------------------
    # SKILL ANALYSIS
    # ----------------------------------------------

    with tabs[1]:
        st.subheader("Your Skill Gap Analysis")

        gaps = calculate_skill_gaps(profile)

        for item in gaps:
            st.write(f"**{item['skill']}**")

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "Your Level",
                item["current"]
                if item["current"] is not None
                else "Not reported"
            )

            c2.metric("Required Level", item["required"])
            c3.write(f"**Status:** {item['status']}")

            if item["current"] is not None:
                st.progress(
                    min(item["current"] / item["required"], 1.0)
                )

            if item["status"] == "Needs practice":
                st.warning("Assessment results indicate this skill needs practice.")
            elif item["status"] == "Skill gap":
                st.info(f"Improve by approximately {item['gap']} level(s).")
            elif item["status"] == "Requirement met":
                st.success("Initial skill requirement met.")
            else:
                st.caption("Current proficiency has not been reported.")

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

            c1.metric("Duration", f"{len(roadmap)} weeks")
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
                    st.write(f"**Time:** {item['hours']} hours")
                    st.write(f"**Activity:** {item['activity']}")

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
                st.warning("No MCQs available for this role.")
            else:
                with st.form("mcq_form"):
                    for number, question in enumerate(questions, 1):
                        st.write(
                            f"**Q{number}. {question['question']}**"
                        )
                        st.caption(f"Skill: {question['skill']}")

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
                        if st.session_state.get(f"mcq_{q['id']}") is None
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

                    c1.metric("Score", f"{result['score']}%")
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

            role_skills = list(CAREER_REQUIREMENTS.get(role, {}).keys())

            short_questions = [
                (skill, SHORT_ANSWER_BANK[skill])
                for skill in role_skills
                if skill in SHORT_ANSWER_BANK
            ][:3]

            st.write(
                "Answer the following questions in your own words. "
                "Try to explain concepts clearly and include examples."
            )

            if not short_questions:
                st.warning("No short-answer questions are available.")
            else:
                with st.form("short_answer_form"):
                    short_answers = []

                    for number, (skill, question) in enumerate(
                        short_questions, 1
                    ):
                        st.write(f"**Q{number}. {question}**")
                        st.caption(f"Skill: {skill}")

                        answer = st.text_area(
                            "Your answer",
                            height=120,
                            key=f"short_{number}"
                        )

                        short_answers.append(answer)
                        st.divider()

                    submit_short = st.form_submit_button(
                        "Submit Short Answers for Evaluation",
                        type="primary",
                        use_container_width=True
                    )

                if submit_short:
                    if any(not answer.strip() for answer in short_answers):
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

                                st.session_state["latest_short_result"] = result
                                st.session_state["latest_short_questions"] = (
                                    short_questions
                                )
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

            interview_questions = INTERVIEW_BANK.get(role, [])

            st.write(
                "Answer as if you are speaking to an interviewer. "
                "Use examples from your projects or learning experience."
            )

            st.caption(
                "This is a text-based mock interview. "
                "Voice and video interviews are not included yet."
            )

            if interview_questions:
                with st.form("mock_interview_form"):
                    interview_answers = []

                    for number, question in enumerate(
                        interview_questions, 1
                    ):
                        st.write(f"**Question {number}: {question}**")

                        answer = st.text_area(
                            "Your response",
                            height=130,
                            key=f"interview_{number}"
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

                                st.session_state["latest_interview_result"] = result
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

        attempts = st.session_state.get("practice_attempts", [])

        if not attempts:
            st.info(
                "Complete an assessment to start tracking your progress."
            )
        else:
            average = round(
                sum(item["score"] for item in attempts) / len(attempts),
                1
            )

            best = max(item["score"] for item in attempts)

            c1, c2, c3 = st.columns(3)

            c1.metric("Total Attempts", len(attempts))
            c2.metric("Average Score", f"{average}%")
            c3.metric("Best Score", f"{best}%")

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
                "Scores and attempts are currently stored in the "
                "Streamlit session and reset when the session ends."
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

# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="PathPilot AI",
    page_icon="🧭",
    layout="wide"
)

st.title("🧭 PathPilot AI")
st.subheader("Discover your path. Bridge your gaps. Build your future.")

st.write(
    "Your personalised AI-powered career development platform."
)


# --------------------------------------------------
# 2. CAREER REQUIREMENTS
# --------------------------------------------------

CAREER_REQUIREMENTS = {
    "AI/ML Engineer": {
        "Python": 4,
        "Statistics": 4,
        "Linear Algebra": 3,
        "NumPy": 4,
        "Pandas": 4,
        "Machine Learning": 4
    },

    "Generative AI Engineer": {
        "Python": 4,
        "Machine Learning": 3,
        "Generative AI": 4,
        "Prompt Engineering": 4,
        "Embeddings": 3,
        "RAG": 4
    },

    "Data Scientist": {
        "Python": 4,
        "Statistics": 4,
        "SQL": 3,
        "Pandas": 4,
        "NumPy": 3,
        "Machine Learning": 4
    },

    "Data Analyst": {
        "SQL": 4,
        "Python": 3,
        "Excel": 4,
        "Statistics": 3,
        "Pandas": 3,
        "Data Visualization": 4
    },

    "Software Developer": {
        "Python": 3,
        "Java": 3,
        "Data Structures": 4,
        "Algorithms": 4,
        "SQL": 3,
        "Git": 3
    },

    "Web Developer": {
        "HTML/CSS": 4,
        "JavaScript": 4,
        "Python": 3,
        "SQL": 3,
        "Git": 3
    },

    "Cybersecurity Analyst": {
        "Networking": 4,
        "Linux": 4,
        "Cybersecurity": 4,
        "Python": 3,
        "SQL": 2
    },

    "Cloud Engineer": {
        "Linux": 4,
        "Networking": 4,
        "Cloud Computing": 4,
        "Python": 3,
        "Git": 3
    },

    "UI/UX Designer": {
        "UI/UX Design": 4,
        "Figma": 4,
        "Design": 4,
        "Prototyping": 4
    }
}


# --------------------------------------------------
# 3. INTEREST MAPPING
# --------------------------------------------------

INTEREST_MAPPING = {
    "Artificial Intelligence / Machine Learning": [
        "AI/ML Engineer",
        "Data Scientist"
    ],

    "Generative AI": [
        "Generative AI Engineer",
        "AI/ML Engineer"
    ],

    "Data Science": [
        "Data Scientist",
        "Data Analyst"
    ],

    "Web Development": [
        "Web Developer",
        "Software Developer"
    ],

    "Cybersecurity": [
        "Cybersecurity Analyst"
    ],

    "Cloud Computing / DevOps": [
        "Cloud Engineer"
    ],

    "UI/UX Design": [
        "UI/UX Designer"
    ]
}


# --------------------------------------------------
# 4. SKILL LIST
# --------------------------------------------------

ALL_SKILLS = [
    "Python",
    "Java",
    "SQL",
    "Statistics",
    "Linear Algebra",
    "NumPy",
    "Pandas",
    "Machine Learning",
    "Generative AI",
    "Prompt Engineering",
    "Embeddings",
    "RAG",
    "Data Structures",
    "Algorithms",
    "Excel",
    "Data Visualization",
    "HTML/CSS",
    "JavaScript",
    "Git",
    "Linux",
    "Networking",
    "Cybersecurity",
    "Cloud Computing",
    "UI/UX Design",
    "Figma",
    "Design",
    "Prototyping"
]


# --------------------------------------------------
# 5. PRACTICE ARENA QUESTION BANK
# --------------------------------------------------

QUESTION_BANK = [

    # PYTHON

    {
        "id": 1,
        "skill": "Python",
        "question": "Which data type is immutable in Python?",
        "options": ["List", "Dictionary", "Tuple", "Set"],
        "answer": "Tuple",
        "explanation": "A tuple cannot be modified after it is created."
    },

    {
        "id": 2,
        "skill": "Python",
        "question": "What is the output of len([10, 20, 30])?",
        "options": ["2", "3", "4", "30"],
        "answer": "3",
        "explanation": "The list contains three elements."
    },

    # SQL

    {
        "id": 3,
        "skill": "SQL",
        "question": "Which SQL command is used to retrieve data?",
        "options": ["INSERT", "UPDATE", "SELECT", "DELETE"],
        "answer": "SELECT",
        "explanation": "SELECT retrieves records from a database table."
    },

    {
        "id": 4,
        "skill": "SQL",
        "question": "Which clause filters grouped records?",
        "options": ["WHERE", "ORDER BY", "HAVING", "LIMIT"],
        "answer": "HAVING",
        "explanation": "HAVING filters groups after GROUP BY is applied."
    },

    # STATISTICS

    {
        "id": 5,
        "skill": "Statistics",
        "question": "What does the median represent?",
        "options": [
            "Most frequent value",
            "Middle value in ordered data",
            "Sum of all values",
            "Difference between maximum and minimum"
        ],
        "answer": "Middle value in ordered data",
        "explanation": "The median is the middle value after sorting the data."
    },

    {
        "id": 6,
        "skill": "Statistics",
        "question": "Which measure is most affected by extreme values?",
        "options": ["Median", "Mode", "Mean", "Quartile"],
        "answer": "Mean",
        "explanation": "Extreme values can pull the mean away from the centre."
    },

    # PANDAS

    {
        "id": 7,
        "skill": "Pandas",
        "question": "Which Pandas function reads a CSV file?",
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
        "question": "Which attribute gives the dimensions of a DataFrame?",
        "options": [".size", ".shape", ".columns", ".index"],
        "answer": ".shape",
        "explanation": "DataFrame.shape returns the number of rows and columns."
    },

    # MACHINE LEARNING

    {
        "id": 9,
        "skill": "Machine Learning",
        "question": "Which algorithm is commonly used for classification?",
        "options": [
            "Linear Regression",
            "Logistic Regression",
            "K-Means only",
            "PCA"
        ],
        "answer": "Logistic Regression",
        "explanation": "Logistic Regression is commonly used for classification."
    },

    {
        "id": 10,
        "skill": "Machine Learning",
        "question": "What is overfitting?",
        "options": [
            "Model performs poorly on training data",
            "Model memorises training data and generalises poorly",
            "Model has no parameters",
            "Model uses too little data"
        ],
        "answer": "Model memorises training data and generalises poorly",
        "explanation": "An overfitted model performs well on training data but poorly on unseen data."
    },

    # LINEAR ALGEBRA

    {
        "id": 11,
        "skill": "Linear Algebra",
        "question": "What is the dimension of a matrix with 3 rows and 2 columns?",
        "options": ["2 × 3", "3 × 2", "3 × 3", "2 × 2"],
        "answer": "3 × 2",
        "explanation": "Matrix dimensions are written as rows × columns."
    },

    {
        "id": 12,
        "skill": "Linear Algebra",
        "question": "When can two matrices be multiplied?",
        "options": [
            "Both must be square",
            "Columns of first must equal rows of second",
            "Both must have the same dimensions",
            "Both must be diagonal"
        ],
        "answer": "Columns of first must equal rows of second",
        "explanation": "Matrix multiplication is possible when the inner dimensions match."
    },

    # GENERATIVE AI

    {
        "id": 13,
        "skill": "Generative AI",
        "question": "What is the main purpose of a Large Language Model?",
        "options": [
            "Store files",
            "Understand and generate language",
            "Manage network hardware",
            "Create database tables"
        ],
        "answer": "Understand and generate language",
        "explanation": "LLMs process and generate human language based on learned patterns."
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
        "explanation": "Retrieval-Augmented Generation retrieves relevant information before generating an answer."
    },

    # PROMPT ENGINEERING

    {
        "id": 15,
        "skill": "Prompt Engineering",
        "question": "Which prompt is generally more effective?",
        "options": [
            "Do something useful",
            "Explain Python",
            "Explain Python loops with two beginner-friendly examples",
            "Write anything"
        ],
        "answer": "Explain Python loops with two beginner-friendly examples",
        "explanation": "Clear instructions and context help produce more relevant outputs."
    },

    {
        "id": 16,
        "skill": "Prompt Engineering",
        "question": "What is zero-shot prompting?",
        "options": [
            "Giving no task",
            "Asking a model to perform a task without examples",
            "Providing many examples",
            "Training a model from scratch"
        ],
        "answer": "Asking a model to perform a task without examples",
        "explanation": "Zero-shot prompting provides instructions without example demonstrations."
    },

    # EMBEDDINGS

    {
        "id": 17,
        "skill": "Embeddings",
        "question": "What do text embeddings represent?",
        "options": [
            "Text as numerical vectors",
            "Text as images",
            "Text as audio",
            "Text as database tables"
        ],
        "answer": "Text as numerical vectors",
        "explanation": "Embeddings represent text as numerical vectors that capture semantic meaning."
    },

    {
        "id": 18,
        "skill": "Embeddings",
        "question": "Which measure is commonly used to compare embedding similarity?",
        "options": [
            "Temperature",
            "Cosine similarity",
            "File size",
            "Page rank"
        ],
        "answer": "Cosine similarity",
        "explanation": "Cosine similarity measures the angle-based similarity between vectors."
    },

    # HTML/CSS

    {
        "id": 19,
        "skill": "HTML/CSS",
        "question": "Which HTML tag creates a hyperlink?",
        "options": ["<p>", "<a>", "<h1>", "<div>"],
        "answer": "<a>",
        "explanation": "The anchor tag <a> creates hyperlinks."
    },

    {
        "id": 20,
        "skill": "HTML/CSS",
        "question": "Which CSS property changes text colour?",
        "options": ["background", "font-size", "color", "display"],
        "answer": "color",
        "explanation": "The CSS color property changes the foreground text colour."
    },

    # JAVASCRIPT

    {
        "id": 21,
        "skill": "JavaScript",
        "question": "Which keyword declares a block-scoped variable?",
        "options": ["var", "let", "define", "int"],
        "answer": "let",
        "explanation": "let declares a block-scoped variable in JavaScript."
    },

    {
        "id": 22,
        "skill": "JavaScript",
        "question": "Which operator checks both value and type equality?",
        "options": ["=", "==", "===", "!="],
        "answer": "===",
        "explanation": "The strict equality operator checks both value and type."
    },

    # GIT

    {
        "id": 23,
        "skill": "Git",
        "question": "Which command records changes in the local repository?",
        "options": [
            "git push",
            "git commit",
            "git clone",
            "git status"
        ],
        "answer": "git commit",
        "explanation": "git commit records staged changes in the local repository."
    },

    {
        "id": 24,
        "skill": "Git",
        "question": "Which command downloads a remote repository?",
        "options": [
            "git clone",
            "git add",
            "git commit",
            "git init"
        ],
        "answer": "git clone",
        "explanation": "git clone creates a local copy of a remote repository."
    },

    # LINUX

    {
        "id": 25,
        "skill": "Linux",
        "question": "Which command lists files in a directory?",
        "options": ["cd", "ls", "pwd", "mkdir"],
        "answer": "ls",
        "explanation": "The ls command lists files and directories."
    },

    {
        "id": 26,
        "skill": "Linux",
        "question": "Which command displays the current directory?",
        "options": ["pwd", "cd", "rm", "touch"],
        "answer": "pwd",
        "explanation": "pwd displays the present working directory."
    },

    # NETWORKING

    {
        "id": 27,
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
        "id": 28,
        "skill": "Networking",
        "question": "Which protocol is commonly used for secure web browsing?",
        "options": ["HTTP", "FTP", "HTTPS", "SMTP"],
        "answer": "HTTPS",
        "explanation": "HTTPS uses encryption to secure communication between browsers and websites."
    },

    # CYBERSECURITY

    {
        "id": 29,
        "skill": "Cybersecurity",
        "question": "What is phishing?",
        "options": [
            "A data compression method",
            "A fraudulent attempt to obtain sensitive information",
            "A network routing protocol",
            "A database backup method"
        ],
        "answer": "A fraudulent attempt to obtain sensitive information",
        "explanation": "Phishing uses deceptive messages or websites to steal sensitive information."
    },

    {
        "id": 30,
        "skill": "Cybersecurity",
        "question": "What is the purpose of multi-factor authentication?",
        "options": [
            "Increase internet speed",
            "Add another layer of identity verification",
            "Delete passwords",
            "Compress files"
        ],
        "answer": "Add another layer of identity verification",
        "explanation": "MFA requires more than one form of verification."
    },

    # CLOUD COMPUTING

    {
        "id": 31,
        "skill": "Cloud Computing",
        "question": "What does cloud computing provide?",
        "options": [
            "Computing resources over the internet",
            "Only offline storage",
            "Only desktop applications",
            "Physical keyboard access"
        ],
        "answer": "Computing resources over the internet",
        "explanation": "Cloud computing provides services such as storage, servers and databases over the internet."
    },

    {
        "id": 32,
        "skill": "Cloud Computing",
        "question": "Which is an example of an object storage service?",
        "options": [
            "Amazon S3",
            "Microsoft Word",
            "Git",
            "HTML"
        ],
        "answer": "Amazon S3",
        "explanation": "Amazon S3 is an object storage service."
    },

    # UI/UX DESIGN

    {
        "id": 33,
        "skill": "UI/UX Design",
        "question": "What is the main focus of UX design?",
        "options": [
            "User experience and usability",
            "Only colour selection",
            "Server configuration",
            "Database indexing"
        ],
        "answer": "User experience and usability",
        "explanation": "UX design focuses on making products useful, accessible and easy to use."
    },

    {
        "id": 34,
        "skill": "UI/UX Design",
        "question": "What is a wireframe?",
        "options": [
            "A high-quality final animation",
            "A basic layout of a user interface",
            "A database schema",
            "A programming language"
        ],
        "answer": "A basic layout of a user interface",
        "explanation": "A wireframe shows the basic structure and layout of a screen."
    },

    # FIGMA

    {
        "id": 35,
        "skill": "Figma",
        "question": "What is Figma primarily used for?",
        "options": [
            "Interface design and prototyping",
            "Database management",
            "Operating system development",
            "Network monitoring"
        ],
        "answer": "Interface design and prototyping",
        "explanation": "Figma is a collaborative interface design and prototyping tool."
    },

    {
        "id": 36,
        "skill": "Figma",
        "question": "What does a component help designers do?",
        "options": [
            "Reuse design elements",
            "Delete all frames",
            "Write backend code",
            "Create database queries"
        ],
        "answer": "Reuse design elements",
        "explanation": "Components allow reusable design elements across a project."
    },

    # EXCEL

    {
        "id": 37,
        "skill": "Excel",
        "question": "Which Excel function calculates the average?",
        "options": ["SUM()", "COUNT()", "AVERAGE()", "MAX()"],
        "answer": "AVERAGE()",
        "explanation": "AVERAGE() calculates the arithmetic mean of selected values."
    },

    {
        "id": 38,
        "skill": "Excel",
        "question": "Which Excel feature helps summarise large datasets?",
        "options": [
            "Pivot Table",
            "WordArt",
            "Page Layout",
            "Spell Check"
        ],
        "answer": "Pivot Table",
        "explanation": "Pivot Tables summarise and analyse data efficiently."
    },

    # DATA VISUALIZATION

    {
        "id": 39,
        "skill": "Data Visualization",
        "question": "Which chart is useful for showing trends over time?",
        "options": [
            "Pie chart",
            "Line chart",
            "Scatter plot only",
            "Doughnut chart"
        ],
        "answer": "Line chart",
        "explanation": "Line charts are commonly used to display changes over time."
    },

    {
        "id": 40,
        "skill": "Data Visualization",
        "question": "Which chart is suitable for comparing categories?",
        "options": [
            "Bar chart",
            "Line chart only",
            "Map only",
            "Area chart only"
        ],
        "answer": "Bar chart",
        "explanation": "Bar charts make it easy to compare values across categories."
    },

    # DATA STRUCTURES

    {
        "id": 41,
        "skill": "Data Structures",
        "question": "Which data structure follows LIFO?",
        "options": ["Queue", "Stack", "Tree", "Graph"],
        "answer": "Stack",
        "explanation": "A stack follows Last In, First Out."
    },

    {
        "id": 42,
        "skill": "Data Structures",
        "question": "Which data structure follows FIFO?",
        "options": ["Stack", "Queue", "Tree", "Heap"],
        "answer": "Queue",
        "explanation": "A queue follows First In, First Out."
    },

    # ALGORITHMS

    {
        "id": 43,
        "skill": "Algorithms",
        "question": "What is the time complexity of binary search on sorted data?",
        "options": ["O(n)", "O(log n)", "O(n²)", "O(1)"],
        "answer": "O(log n)",
        "explanation": "Binary search halves the search space at each step."
    },

    {
        "id": 44,
        "skill": "Algorithms",
        "question": "Which algorithm is commonly used to find the shortest path in a graph with non-negative edge weights?",
        "options": [
            "Bubble Sort",
            "Dijkstra's algorithm",
            "Binary Search",
            "Merge Sort"
        ],
        "answer": "Dijkstra's algorithm",
        "explanation": "Dijkstra's algorithm finds shortest paths when edge weights are non-negative."
    }
]


# --------------------------------------------------
# 6. SKILL GAP ANALYSIS
# --------------------------------------------------

def calculate_skill_gaps(profile):

    role = profile.get("target_role")

    if role not in CAREER_REQUIREMENTS:
        return []

    required_skills = CAREER_REQUIREMENTS[role]
    current_skills = profile.get("current_skills", {})
    assessed_weak_skills = profile.get("assessment_weak_skills", [])

    results = []

    for skill, required_level in required_skills.items():

        current_level = current_skills.get(skill)

        if current_level is None:
            gap = None
            status = "Not reported"

        else:
            gap = max(0, required_level - current_level)

            if gap == 0:
                status = "Requirement met"
            else:
                status = "Skill gap"

        if skill in assessed_weak_skills:
            status = "Needs practice"

        results.append({
            "skill": skill,
            "current_level": current_level,
            "required_level": required_level,
            "gap": gap,
            "status": status
        })

    results.sort(
        key=lambda item: (
            0 if item["status"] == "Needs practice" else
            1 if item["status"] == "Skill gap" else
            2 if item["status"] == "Not reported" else
            3,
            -(item["gap"] or 0)
        )
    )

    return results


# --------------------------------------------------
# 7. CAREER RECOMMENDATIONS
# --------------------------------------------------

def recommend_careers(profile):

    current_skills = profile.get("current_skills", {})
    interests = profile.get("interests", [])

    interest_roles = []

    for interest in interests:
        interest_roles.extend(
            INTEREST_MAPPING.get(interest, [])
        )

    recommendations = []

    for role, required_skills in CAREER_REQUIREMENTS.items():

        matched_skills = 0

        for skill in required_skills:
            if skill in current_skills:
                matched_skills += 1

        skill_score = (
            matched_skills / len(required_skills)
        ) * 65

        interest_score = 35 if role in interest_roles else 0

        total_score = skill_score + interest_score

        recommendations.append({
            "role": role,
            "score": round(total_score, 1),
            "matched_skills": matched_skills,
            "total_skills": len(required_skills)
        })

    recommendations.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return recommendations


# --------------------------------------------------
# 8. PERSONALIZED LEARNING ROADMAP
# --------------------------------------------------

def generate_learning_roadmap(profile):

    role = profile.get("target_role")

    if role not in CAREER_REQUIREMENTS:

        recommendations = recommend_careers(profile)

        if not recommendations:
            return None, None

        role = recommendations[0]["role"]

    temp_profile = profile.copy()
    temp_profile["target_role"] = role

    skill_gaps = calculate_skill_gaps(temp_profile)

    priority_skills = [
        item["skill"] for item in skill_gaps
    ]

    if not priority_skills:
        priority_skills = list(
            CAREER_REQUIREMENTS[role].keys()
        )

    total_weeks = profile["target_timeline_weeks"]
    hours_per_week = profile["learning_hours_per_week"]

    project_ideas = {
        "AI/ML Engineer":
            "Build a machine learning prediction project.",

        "Generative AI Engineer":
            "Build a RAG-based question-answering application.",

        "Data Scientist":
            "Build an end-to-end data analysis and prediction project.",

        "Data Analyst":
            "Create an interactive data analysis dashboard.",

        "Software Developer":
            "Build a functional application using your programming skills.",

        "Web Developer":
            "Build and deploy a responsive website.",

        "Cybersecurity Analyst":
            "Create a basic security analysis lab project.",

        "Cloud Engineer":
            "Deploy a simple application using cloud services.",

        "UI/UX Designer":
            "Design a complete application prototype in Figma."
    }

    roadmap = []

    for week in range(1, total_weeks + 1):

        if total_weeks <= len(priority_skills):

            start = (
                (week - 1) * len(priority_skills)
            ) // total_weeks

            end = (
                week * len(priority_skills)
            ) // total_weeks

            focus_skills = priority_skills[start:end]

        else:

            skill_index = (
                (week - 1) % len(priority_skills)
            )

            focus_skills = [
                priority_skills[skill_index]
            ]

        cycle = (week - 1) // len(priority_skills)

        if cycle == 0:
            activity = "Learn fundamentals and understand core concepts."

        elif cycle == 1:
            activity = "Solve exercises and practise important concepts."

        elif cycle == 2:
            activity = "Build small practical exercises or mini projects."

        else:
            activity = "Revise concepts, solve problems and assess your progress."

        project = None

        if week == total_weeks:
            activity = (
                "Complete your final project, revise important concepts "
                "and evaluate your learning."
            )

            project = project_ideas.get(role)

        roadmap.append({
            "week": week,
            "skills": focus_skills,
            "hours": hours_per_week,
            "activity": activity,
            "project": project
        })

    return roadmap, role


# --------------------------------------------------
# 9. PRACTICE ARENA FUNCTIONS
# --------------------------------------------------

def get_practice_questions(role):

    required_skills = CAREER_REQUIREMENTS.get(role, {})

    questions = [
        question
        for question in QUESTION_BANK
        if question["skill"] in required_skills
    ]

    return questions[:10]


def evaluate_practice_answers(questions):

    correct_answers = 0
    skill_results = {}

    for question in questions:

        selected_answer = st.session_state.get(
            f"practice_{question['id']}"
        )

        skill = question["skill"]

        if skill not in skill_results:
            skill_results[skill] = {
                "correct": 0,
                "total": 0
            }

        skill_results[skill]["total"] += 1

        if selected_answer == question["answer"]:

            correct_answers += 1
            skill_results[skill]["correct"] += 1

    total_questions = len(questions)

    score = round(
        (correct_answers / total_questions) * 100
    ) if total_questions else 0

    weak_skills = []

    for skill, result in skill_results.items():

        percentage = (
            result["correct"] / result["total"]
        ) * 100

        if percentage < 60:
            weak_skills.append(skill)

    return {
        "correct": correct_answers,
        "total": total_questions,
        "score": score,
        "weak_skills": weak_skills,
        "skill_results": skill_results
    }


# --------------------------------------------------
# 10. ONBOARDING
# --------------------------------------------------

st.header("👤 Student Profile")

with st.expander(
    "Create or update your profile",
    expanded="student_profile" not in st.session_state
):

    name = st.text_input("Your Name")

    degree = st.selectbox(
        "Degree",
        ["B.Tech", "B.E.", "B.Sc.", "BCA", "MCA", "M.Tech", "Other"]
    )

    branch = st.text_input(
        "Branch / Specialisation",
        placeholder="Example: Computer Science and Engineering"
    )

    year = st.selectbox(
        "Current Year",
        ["1st Year", "2nd Year", "3rd Year", "4th Year", "Graduate"]
    )

    interests = st.multiselect(
        "Select your career interests",
        list(INTEREST_MAPPING.keys())
    )

    target_role = st.selectbox(
        "Target Career Role",
        [
            "Not sure yet",
            "AI/ML Engineer",
            "Generative AI Engineer",
            "Data Scientist",
            "Data Analyst",
            "Software Developer",
            "Web Developer",
            "Cybersecurity Analyst",
            "Cloud Engineer",
            "UI/UX Designer",
            "Other"
        ]
    )

    custom_role = ""

    if target_role == "Other":
        custom_role = st.text_input(
            "Enter your target role"
        )

    st.divider()

    st.write("### Your Current Skills")

    selected_skills = st.multiselect(
        "Select the skills you currently know",
        ALL_SKILLS
    )

    skill_levels = {}

    for skill in selected_skills:

        skill_levels[skill] = st.slider(
            f"{skill} proficiency",
            min_value=1,
            max_value=5,
            value=2,
            key=f"skill_level_{skill}"
        )

    st.caption(
        "1 = Beginner | 2 = Basic | 3 = Intermediate | "
        "4 = Advanced | 5 = Strong"
    )

    st.divider()

    experience = st.text_area(
        "Experience",
        placeholder="Internships, workshops or other experience"
    )

    projects = st.text_area(
        "Projects",
        placeholder="Mention projects you have completed"
    )

    certifications = st.text_area(
        "Certifications",
        placeholder="Mention relevant certifications"
    )

    learning_hours = st.slider(
        "Available learning hours per week",
        min_value=1,
        max_value=40,
        value=10
    )

    timeline = st.selectbox(
        "Your target learning timeline",
        [4, 8, 12, 16, 24, 36, 52],
        index=2,
        format_func=lambda x: f"{x} weeks"
    )

    learning_preferences = st.multiselect(
        "Preferred learning methods",
        [
            "Project-based learning",
            "Video tutorials",
            "Documentation",
            "Practical exercises",
            "Quizzes",
            "Online courses"
        ]
    )

    constraints = st.text_area(
        "Any learning constraints?",
        placeholder="Example: Limited internet, college workload, etc."
    )

    if st.button(
        "Save My Profile",
        type="primary",
        use_container_width=True
    ):

        if not name.strip():
            st.error("Please enter your name.")

        elif not branch.strip():
            st.error("Please enter your branch.")

        elif not interests:
            st.error("Please select at least one career interest.")

        elif target_role == "Other" and not custom_role.strip():
            st.error("Please enter your target role.")

        else:

            final_role = (
                custom_role.strip()
                if target_role == "Other"
                else target_role
            )

            profile = {
                "name": name,
                "degree": degree,
                "branch": branch,
                "year": year,
                "interests": interests,
                "target_role": final_role,
                "career_undecided": target_role == "Not sure yet",
                "current_skills": skill_levels,
                "experience": experience,
                "projects": projects,
                "certifications": certifications,
                "learning_hours_per_week": learning_hours,
                "target_timeline_weeks": timeline,
                "learning_preferences": learning_preferences,
                "constraints": constraints,
                "assessment_weak_skills": []
            }

            st.session_state["student_profile"] = profile

            st.session_state["practice_attempts"] = []

            st.success("Your profile has been saved!")

            st.rerun()


# --------------------------------------------------
# 11. MAIN DASHBOARD
# --------------------------------------------------

if "student_profile" in st.session_state:

    profile = st.session_state["student_profile"]

    st.divider()

    st.header(
        f"Welcome, {profile['name']}! 👋"
    )

    tabs = st.tabs([
        "🏠 Dashboard",
        "📊 Skill Analysis",
        "🗺️ Learning Roadmap",
        "🎯 Practice Arena",
        "📈 Progress"
    ])


    # --------------------------------------------------
    # TAB 1: DASHBOARD
    # --------------------------------------------------

    with tabs[0]:

        st.subheader("Your Career Dashboard")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Target Role",
            profile["target_role"]
        )

        col2.metric(
            "Learning Hours / Week",
            f"{profile['learning_hours_per_week']} hrs"
        )

        col3.metric(
            "Learning Timeline",
            f"{profile['target_timeline_weeks']} weeks"
        )

        st.divider()

        st.subheader("Your Profile")

        st.write(f"**Degree:** {profile['degree']}")

        st.write(f"**Branch:** {profile['branch']}")

        st.write(f"**Year:** {profile['year']}")

        st.write(
            "**Career Interests:** "
            + ", ".join(profile["interests"])
        )

        st.write(
            "**Skills:** "
            + (
                ", ".join(profile["current_skills"].keys())
                if profile["current_skills"]
                else "No skills reported yet"
            )
        )

        if profile["projects"]:
            st.write("**Projects:**", profile["projects"])

        if profile["experience"]:
            st.write("**Experience:**", profile["experience"])

        st.divider()

        st.subheader("Recommended Career Paths")

        recommendations = recommend_careers(profile)

        for item in recommendations[:3]:

            st.write(
                f"**{item['role']}** — "
                f"{item['score']}% profile match"
            )

            st.progress(
                min(item["score"] / 100, 1.0)
            )

            st.caption(
                f"Skills reported: {item['matched_skills']} "
                f"out of {item['total_skills']}"
            )


    # --------------------------------------------------
    # TAB 2: SKILL ANALYSIS
    # --------------------------------------------------

    with tabs[1]:

        st.subheader("Your Skill Gap Analysis")

        analysis_role = profile["target_role"]

        if analysis_role not in CAREER_REQUIREMENTS:

            recommendations = recommend_careers(profile)

            if recommendations:
                analysis_role = recommendations[0]["role"]

                st.info(
                    f"Your selected role is not in the current "
                    f"career database. Showing analysis for "
                    f"{analysis_role} instead."
                )

        gaps = calculate_skill_gaps({
            **profile,
            "target_role": analysis_role
        })

        if gaps:

            st.write(
                f"### Skills required for {analysis_role}"
            )

            for item in gaps:

                skill = item["skill"]
                current = item["current_level"]
                required = item["required_level"]

                st.write(f"**{skill}**")

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Your Level",
                    current if current is not None else "Not reported"
                )

                col2.metric(
                    "Required Level",
                    required
                )

                col3.write(
                    f"**Status:** {item['status']}"
                )

                if current is not None:

                    st.progress(
                        min(current / required, 1.0)
                    )

                if item["status"] == "Needs practice":
                    st.warning(
                        "Your Practice Arena results indicate "
                        "that this skill needs more attention."
                    )

                elif item["status"] == "Skill gap":
                    st.info(
                        f"Improve this skill by approximately "
                        f"{item['gap']} level(s)."
                    )

                elif item["status"] == "Not reported":
                    st.caption(
                        "You have not reported your current level "
                        "for this skill."
                    )

                else:
                    st.success("You meet the initial skill requirement.")

                st.divider()

        else:
            st.info("No skill analysis is available yet.")


    # --------------------------------------------------
    # TAB 3: LEARNING ROADMAP
    # --------------------------------------------------

    with tabs[2]:

        st.subheader("Your Personalised Learning Roadmap")

        roadmap, roadmap_role = generate_learning_roadmap(profile)

        if roadmap is None:

            st.warning(
                "A roadmap could not be generated. "
                "Please update your career profile."
            )

        else:

            st.success(
                f"Your learning path: {roadmap_role}"
            )

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Total Duration",
                f"{len(roadmap)} Weeks"
            )

            col2.metric(
                "Hours Per Week",
                f"{profile['learning_hours_per_week']} hrs"
            )

            col3.metric(
                "Total Learning Hours",
                f"{len(roadmap) * profile['learning_hours_per_week']} hrs"
            )

            st.divider()

            st.write(
                "Each week is divided into approximately "
                "40% concepts, 40% practical work and "
                "20% revision or assessment."
            )

            for item in roadmap:

                with st.expander(
                    f"Week {item['week']} — "
                    f"{', '.join(item['skills'])}"
                ):

                    st.write(
                        f"**Time available:** {item['hours']} hours"
                    )

                    st.write(
                        "**Skills to focus on:** "
                        + ", ".join(item["skills"])
                    )

                    st.write(
                        "**Weekly activity:** "
                        + item["activity"]
                    )

                    st.write("**Suggested time distribution:**")

                    st.write("- Concepts: 40%")

                    st.write("- Practical work: 40%")

                    st.write("- Revision and assessment: 20%")

                    if item["project"]:

                        st.success(
                            f"**Final Project:** {item['project']}"
                        )

            if profile.get("assessment_weak_skills"):

                st.info(
                    "This roadmap prioritises skills identified "
                    "as weak in your latest Practice Arena attempt."
                )


    # --------------------------------------------------
    # TAB 4: PRACTICE ARENA
    # --------------------------------------------------

    with tabs[3]:

        st.subheader("🎯 Practice Arena")

        st.write(
            "Test your knowledge, identify weak areas and "
            "track your improvement."
        )

        practice_role = profile["target_role"]

        if practice_role not in CAREER_REQUIREMENTS:

            recommendations = recommend_careers(profile)

            if recommendations:
                practice_role = recommendations[0]["role"]

                st.info(
                    f"Using your top recommended role: {practice_role}"
                )

        st.write(f"**Assessment Role:** {practice_role}")

        questions = get_practice_questions(practice_role)

        if not questions:

            st.warning(
                "No questions are available for this role yet."
            )

        else:

            st.write(
                f"**Number of Questions:** {len(questions)}"
            )

            st.caption(
                "Choose one answer for each question and submit "
                "when you finish. Your answers are evaluated locally."
            )

            with st.form("practice_test_form"):

                for number, question in enumerate(
                    questions,
                    start=1
                ):

                    st.write(
                        f"**Q{number}. {question['question']}**"
                    )

                    st.caption(
                        f"Skill: {question['skill']}"
                    )

                    st.radio(
                        "Select your answer",
                        question["options"],
                        index=None,
                        key=f"practice_{question['id']}"
                    )

                    st.divider()

                submitted = st.form_submit_button(
                    "Submit Assessment",
                    type="primary",
                    use_container_width=True
                )

            if submitted:

                unanswered = [
                    question
                    for question in questions
                    if st.session_state.get(
                        f"practice_{question['id']}"
                    ) is None
                ]

                if unanswered:

                    st.warning(
                        f"Please answer all questions. "
                        f"{len(unanswered)} question(s) remain unanswered."
                    )

                else:

                    result = evaluate_practice_answers(
                        questions
                    )

                    attempt = {
                        "date": datetime.now().strftime(
                            "%d-%m-%Y %H:%M"
                        ),
                        "role": practice_role,
                        "score": result["score"],
                        "correct": result["correct"],
                        "total": result["total"],
                        "weak_skills": result["weak_skills"],
                        "skill_results": result["skill_results"]
                    }

                    if "practice_attempts" not in st.session_state:
                        st.session_state["practice_attempts"] = []

                    st.session_state["practice_attempts"].append(
                        attempt
                    )

                    profile["assessment_weak_skills"] = (
                        result["weak_skills"]
                    )

                    st.session_state["student_profile"] = profile

                    st.session_state["latest_practice_result"] = result

                    st.rerun()

            if "latest_practice_result" in st.session_state:

                result = st.session_state[
                    "latest_practice_result"
                ]

                st.divider()

                st.subheader("Your Latest Assessment Result")

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Score",
                    f"{result['score']}%"
                )

                col2.metric(
                    "Correct Answers",
                    f"{result['correct']} / {result['total']}"
                )

                col3.metric(
                    "Incorrect Answers",
                    result["total"] - result["correct"]
                )

                st.progress(
                    result["score"] / 100
                )

                if result["score"] >= 80:

                    st.success(
                        "Excellent performance! Keep practising "
                        "to strengthen your skills."
                    )

                elif result["score"] >= 50:

                    st.info(
                        "Good attempt. Review the incorrect answers "
                        "and practise the weak areas."
                    )

                else:

                    st.warning(
                        "You need more practice. Focus on the "
                        "fundamentals of the identified skills."
                    )

                st.subheader("Skill-wise Performance")

                for skill, details in result["skill_results"].items():

                    percentage = round(
                        details["correct"] / details["total"] * 100
                    )

                    st.write(
                        f"**{skill}:** "
                        f"{details['correct']}/{details['total']} "
                        f"({percentage}%)"
                    )

                    st.progress(
                        percentage / 100
                    )

                st.subheader("Weak Areas")

                if result["weak_skills"]:

                    for skill in result["weak_skills"]:
                        st.warning(
                            f"Practise more: {skill}"
                        )

                    st.write(
                        "These skills will receive higher priority "
                        "in your skill analysis and learning roadmap."
                    )

                else:

                    st.success(
                        "No weak skills were identified in this attempt."
                    )

                st.subheader("Answer Review")

                for number, question in enumerate(
                    questions,
                    start=1
                ):

                    selected = st.session_state.get(
                        f"practice_{question['id']}"
                    )

                    st.write(
                        f"**Q{number}. {question['question']}**"
                    )

                    st.write(
                        f"Your answer: {selected}"
                    )

                    st.write(
                        f"Correct answer: {question['answer']}"
                    )

                    st.caption(
                        question["explanation"]
                    )

                    if selected == question["answer"]:
                        st.success("Correct")
                    else:
                        st.error("Incorrect")

                    st.divider()


    # --------------------------------------------------
    # TAB 5: PROGRESS TRACKING
    # --------------------------------------------------

    with tabs[4]:

        st.subheader("📈 Your Learning Progress")

        attempts = st.session_state.get(
            "practice_attempts",
            []
        )

        if not attempts:

            st.info(
                "You have not completed any assessments yet. "
                "Take your first Practice Arena test to start tracking progress."
            )

        else:

            latest = attempts[-1]

            average_score = round(
                sum(
                    attempt["score"]
                    for attempt in attempts
                ) / len(attempts),
                1
            )

            best_score = max(
                attempt["score"]
                for attempt in attempts
            )

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Total Attempts",
                len(attempts)
            )

            col2.metric(
                "Average Score",
                f"{average_score}%"
            )

            col3.metric(
                "Best Score",
                f"{best_score}%"
            )

            st.divider()

            st.subheader("Assessment History")

            history = []

            for number, attempt in enumerate(
                attempts,
                start=1
            ):

                history.append({
                    "Attempt": number,
                    "Date": attempt["date"],
                    "Role": attempt["role"],
                    "Score": f"{attempt['score']}%",
                    "Correct": (
                        f"{attempt['correct']}/{attempt['total']}"
                    ),
                    "Weak Skills": (
                        ", ".join(attempt["weak_skills"])
                        if attempt["weak_skills"]
                        else "None"
                    )
                })

            st.dataframe(
                history,
                use_container_width=True,
                hide_index=True
            )

            st.divider()

            st.subheader("Score Improvement")

            st.line_chart(
                {
                    "Assessment Score (%)": [
                        attempt["score"]
                        for attempt in attempts
                    ]
                }
            )

            st.write(
                f"**Latest attempt:** {latest['score']}%"
            )

            st.write(
                f"**Latest weak skills:** "
                + (
                    ", ".join(latest["weak_skills"])
                    if latest["weak_skills"]
                    else "None"
                )
            )

            st.caption(
                "Progress is currently stored in the Streamlit session. "
                "It will reset when the session ends."
            )


# --------------------------------------------------
# 12. FOOTER
# --------------------------------------------------

else:

    st.info(
        "Create your student profile to explore career paths, "
        "analyse your skills, generate a learning roadmap "
        "and access the Practice Arena."
    )

st.divider()

st.caption(
    "PathPilot AI | Discover your path. Bridge your gaps. Build your future."
)