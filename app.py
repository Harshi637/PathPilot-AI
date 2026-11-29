
import streamlit as st

# ==========================================
# 1. CAREER REQUIREMENTS
# ==========================================

CAREER_REQUIREMENTS = {
    "AI/ML Engineer": {
        "Python": 4,
        "Statistics": 4,
        "Linear Algebra": 3,
        "NumPy": 4,
        "Pandas": 4,
        "SQL": 3,
        "Machine Learning": 4,
        "Deep Learning": 3,
        "Generative AI": 3,
        "Git": 3,
        "Model Deployment": 3
    },

    "Generative AI Engineer": {
        "Python": 4,
        "Generative AI": 4,
        "Machine Learning": 3,
        "Deep Learning": 3,
        "SQL": 3,
        "Git": 3,
        "Model Deployment": 4
    },

    "Data Scientist": {
        "Python": 4,
        "Statistics": 4,
        "Linear Algebra": 3,
        "NumPy": 4,
        "Pandas": 4,
        "SQL": 4,
        "Machine Learning": 4,
        "Data Visualization": 3
    },

    "Data Analyst": {
        "Python": 3,
        "SQL": 4,
        "Pandas": 4,
        "Statistics": 3,
        "Data Visualization": 4
    },

    "Software Developer": {
        "Python": 3,
        "C / C++": 3,
        "Java": 3,
        "SQL": 3,
        "Git": 3
    },

    "Web Developer": {
        "HTML / CSS / JavaScript": 4,
        "Python": 2,
        "Git": 3
    },

    "Cybersecurity Analyst": {
        "Python": 3,
        "Linux": 4,
        "Networking": 4,
        "Cybersecurity": 4
    },

    "Cloud Engineer": {
        "Python": 3,
        "Linux": 4,
        "Networking": 3,
        "Cloud Computing": 4,
        "Git": 3
    },

    "UI/UX Designer": {
        "UI/UX Design": 4,
        "Figma": 4,
        "Design": 3,
        "Prototyping": 3
    }
}


# ==========================================
# 2. CAREER INTEREST MAPPING
# ==========================================

INTEREST_MAPPING = {
    "Artificial Intelligence / Machine Learning": "AI/ML",
    "Generative AI": "Generative AI",
    "Data Science": "Data Science",
    "Web Development": "Web Development",
    "Cybersecurity": "Cybersecurity",
    "Cloud Computing / DevOps": "Cloud/DevOps",
    "UI/UX Design": "UI/UX"
}


# ==========================================
# 3. SKILL GAP CALCULATION
# ==========================================

def calculate_skill_gaps(profile):

    role = profile["target_role"]

    if profile["career_undecided"]:
        return None

    requirements = CAREER_REQUIREMENTS.get(role)

    if not requirements:
        return None

    current_skills = profile["current_skills"]

    gaps = []

    for skill, target in requirements.items():

        reported = skill in current_skills
        current = current_skills.get(skill)

        if reported:
            gap = max(0, target - current)

            if gap > 0:
                status = "Needs improvement"
            else:
                status = "Target reached"
        else:
            gap = None
            status = "Not reported"

        gaps.append({
            "skill": skill,
            "current_level": current,
            "target_level": target,
            "gap": gap,
            "status": status
        })

    # Show reported skill gaps first.
    # Unreported skills appear afterwards.

    gaps.sort(
        key=lambda x: (
            x["gap"] is None,
            -(x["gap"] if x["gap"] is not None else 0)
        )
    )

    return gaps


# ==========================================
# 4. CAREER RECOMMENDATION ENGINE
# ==========================================

def recommend_careers(profile):

    current_skills = profile.get("current_skills", {})
    interests = profile.get("interests", [])

    normalised_interests = {
        INTEREST_MAPPING.get(item, item)
        for item in interests
    }

    career_profiles = {

        "AI/ML Engineer": {
            "skills": [
                "Python", "Statistics", "Linear Algebra",
                "NumPy", "Pandas", "Machine Learning",
                "Deep Learning"
            ],
            "interests": ["AI/ML", "Data Science"]
        },

        "Generative AI Engineer": {
            "skills": [
                "Python", "Machine Learning",
                "Deep Learning", "Generative AI", "SQL"
            ],
            "interests": ["Generative AI", "AI/ML"]
        },

        "Data Scientist": {
            "skills": [
                "Python", "Statistics", "Linear Algebra",
                "NumPy", "Pandas", "SQL",
                "Machine Learning"
            ],
            "interests": ["Data Science", "AI/ML"]
        },

        "Data Analyst": {
            "skills": [
                "Python", "SQL", "Pandas",
                "Statistics", "Data Visualization"
            ],
            "interests": ["Data Science"]
        },

        "Software Developer": {
            "skills": [
                "Python", "C / C++", "Java", "SQL", "Git"
            ],
            "interests": ["Web Development"]
        },

        "Web Developer": {
            "skills": [
                "HTML / CSS / JavaScript", "Python", "Git"
            ],
            "interests": ["Web Development", "UI/UX"]
        },

        "Cybersecurity Analyst": {
            "skills": [
                "Python", "Linux", "Networking", "Cybersecurity"
            ],
            "interests": ["Cybersecurity"]
        },

        "Cloud Engineer": {
            "skills": [
                "Python", "Linux", "Networking",
                "Cloud Computing", "Git"
            ],
            "interests": ["Cloud/DevOps"]
        },

        "UI/UX Designer": {
            "skills": [
                "UI/UX Design", "Figma", "Design", "Prototyping"
            ],
            "interests": ["UI/UX"]
        }
    }

    recommendations = []

    for role, details in career_profiles.items():

        required_skills = details["skills"]

        # Missing skills count as zero for coverage.
        # This avoids overstating the student's skill match.

        total_skill_points = sum(
            current_skills.get(skill, 0)
            for skill in required_skills
        )

        maximum_skill_points = len(required_skills) * 5

        skill_score = (
            total_skill_points / maximum_skill_points
        ) * 100

        matching_interests = (
            normalised_interests.intersection(
                details["interests"]
            )
        )

        interest_score = (
            len(matching_interests)
            / len(details["interests"])
        ) * 100

        # Give skills more weight than interests.

        final_score = (
            0.65 * skill_score
            + 0.35 * interest_score
        )

        recommendations.append({
            "role": role,
            "score": round(final_score, 1),
            "skill_score": round(skill_score, 1),
            "interest_score": round(interest_score, 1),
            "interest_match": sorted(matching_interests)
        })

    recommendations.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return recommendations[:3]


# ==========================================
# 5. STREAMLIT CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="PathPilot AI",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 PathPilot AI")

st.subheader(
    "Discover your path. Bridge your gaps. Build your future."
)

st.write(
    "Let's understand your background and career goals "
    "to create a personalised learning journey."
)

st.divider()


# ==========================================
# 6. STUDENT ONBOARDING FORM
# ==========================================

with st.form("student_profile_form"):

    st.header("1. Education")

    name = st.text_input("Your name")

    degree = st.selectbox(
        "Degree",
        ["B.Tech", "B.E.", "B.Sc", "BCA", "MCA", "M.Tech", "Other"]
    )

    branch = st.text_input("Branch / Specialisation")

    year = st.selectbox(
        "Current year",
        ["1st Year", "2nd Year", "3rd Year", "4th Year", "Graduate"]
    )

    st.divider()

    st.header("2. Career Interests")

    interests = st.multiselect(
        "Which domains interest you?",
        [
            "Artificial Intelligence / Machine Learning",
            "Generative AI",
            "Data Science",
            "Web Development",
            "Cybersecurity",
            "Cloud Computing / DevOps",
            "UI/UX Design"
        ]
    )

    target_role = st.selectbox(
        "What is your target career role?",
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

    if target_role == "Other":
        custom_role = st.text_input("Enter your target role")
    else:
        custom_role = ""

    st.divider()

    st.header("3. Current Skills")

    st.write(
        "Select your skills and honestly rate your current familiarity. "
        "These are self-assessment scores, not verified proficiency."
    )

    available_skills = [
        "Python",
        "C / C++",
        "Java",
        "SQL",
        "NumPy",
        "Pandas",
        "Statistics",
        "Linear Algebra",
        "Machine Learning",
        "Deep Learning",
        "Generative AI",
        "Data Visualization",
        "HTML / CSS / JavaScript",
        "Git",
        "Model Deployment",
        "Linux",
        "Networking",
        "Cybersecurity",
        "Cloud Computing",
        "UI/UX Design",
        "Figma",
        "Design",
        "Prototyping"
    ]

    selected_skills = st.multiselect(
        "Select the skills you have some experience with",
        available_skills
    )

    skill_levels = {}

    level_options = {
        "Beginner": 1,
        "Basic": 2,
        "Intermediate": 3,
        "Advanced": 4,
        "Strong": 5
    }

    for skill in selected_skills:

        skill_levels[skill] = st.select_slider(
            f"{skill} familiarity",
            options=list(level_options.keys()),
            value="Beginner",
            key=f"skill_{skill}"
        )

    st.divider()

    st.header("4. Experience")

    experience = st.text_area(
        "Describe your internships, work experience or training",
        placeholder="Mention your experience..."
    )

    projects = st.text_area(
        "Describe projects you have completed",
        placeholder="Mention project names and what you built..."
    )

    certifications = st.text_area(
        "Certifications or courses completed (optional)"
    )

    st.divider()

    st.header("5. Learning Preferences")

    hours_per_week = st.slider(
        "How many hours can you spend learning per week?",
        min_value=1,
        max_value=40,
        value=10
    )

    timeline = st.selectbox(
        "Your target learning timeline (weeks)",
        [4, 8, 12, 16, 24, 36, 52]
    )

    learning_preference = st.multiselect(
        "How do you prefer to learn?",
        [
            "Hands-on projects",
            "Video tutorials",
            "Reading documentation",
            "Practical exercises",
            "Quizzes and assessments",
            "Structured courses"
        ]
    )

    constraints = st.text_area(
        "Any constraints or additional preferences? (optional)",
        placeholder="Example: Limited study time, beginner in programming..."
    )

    submitted = st.form_submit_button(
        "Create My Profile",
        use_container_width=True
    )


# ==========================================
# 7. PROFILE CREATION AND VALIDATION
# ==========================================

if submitted:

    if not name.strip():
        st.error("Please enter your name.")

    elif not branch.strip():
        st.error("Please enter your branch or specialisation.")

    elif not interests:
        st.error("Please select at least one career interest.")

    elif target_role == "Other" and not custom_role.strip():
        st.error("Please enter your target role.")

    else:

        profile = {
            "name": name.strip(),
            "education": degree,
            "branch": branch.strip(),
            "year": year,
            "interests": interests,

            "target_role": (
                custom_role.strip()
                if target_role == "Other"
                else target_role
            ),

            "career_undecided": target_role == "Not sure yet",

            "current_skills": {
                skill: level_options[level]
                for skill, level in skill_levels.items()
            },

            "experience": experience,
            "projects": projects,
            "certifications": certifications,

            "learning_hours_per_week": hours_per_week,
            "target_timeline_weeks": timeline,

            "learning_preference": learning_preference,
            "constraints": constraints
        }

        st.session_state["student_profile"] = profile

        st.success("Your profile has been created!")


# ==========================================
# 8. DISPLAY PROFILE AND ANALYSIS
# ==========================================

if "student_profile" in st.session_state:

    profile = st.session_state["student_profile"]

    st.divider()

    # --------------------------------------
    # PROFILE PREVIEW
    # --------------------------------------

    st.header("Your Profile")

    with st.expander("View Profile Details", expanded=False):
        st.json(profile)

    # --------------------------------------
    # SKILL GAP ANALYSIS
    # --------------------------------------

    st.header("📊 Your Initial Skill Gap Analysis")

    skill_gaps = calculate_skill_gaps(profile)

    if skill_gaps is None:

        st.info(
            "You haven't selected a specific career role yet. "
            "Explore the career recommendations below to identify "
            "a suitable role."
        )

    else:

        st.caption(
            "Skill levels are self-reported. "
            "Practice assessments will help validate your proficiency."
        )

        for item in skill_gaps:

            with st.container(border=True):

                st.write(
                    f"**{item['skill']}**"
                )

                if item["current_level"] is None:

                    st.warning(
                        f"Not reported | Target: "
                        f"{item['target_level']}/5"
                    )

                else:

                    st.progress(
                        item["current_level"] / 5
                    )

                    st.write(
                        f"Current: {item['current_level']}/5 "
                        f"| Target: {item['target_level']}/5 "
                        f"| Gap: {item['gap']}"
                    )

                    if item["gap"] == 0:
                        st.success("Target level reached")

                    else:
                        st.warning("Needs improvement")


    # --------------------------------------
    # CAREER RECOMMENDATIONS
    # --------------------------------------

    st.divider()

    st.header("🎯 Your Career Recommendations")

    st.caption(
        "Career matches are preliminary estimates based on "
        "your selected interests and self-reported skills."
    )

    recommendations = recommend_careers(profile)

    for index, item in enumerate(recommendations, start=1):

        with st.container(border=True):

            st.subheader(
                f"{index}. {item['role']}"
            )

            st.progress(
                item["score"] / 100
            )

            st.write(
                f"**Career Match:** {item['score']}%"
            )

            st.write(
                f"**Skill Coverage Match:** {item['skill_score']}%"
            )

            st.write(
                f"**Interest Match:** {item['interest_score']}%"
            )

            if item["interest_match"]:

                st.write(
                    "**Matching Interests:** "
                    + ", ".join(item["interest_match"])
                )

            else:

                st.caption(
                    "No direct interest match. "
                    "This recommendation is based mainly on skill coverage."
                )

    st.divider()

    st.info(
        "Your profile, skill gaps and career recommendations "
        "are ready for the next stage: personalised learning roadmap."
    )
