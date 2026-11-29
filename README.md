# 🚀 PathPilot AI
### Discover your path. Bridge your gaps. Build your future.

PathPilot AI is an AI-powered career development platform designed to help students explore career opportunities, evaluate their current skills, identify skill gaps, and build personalised learning roadmaps.

It combines structured career data, skill assessments, and Google Gemini AI to provide students with a guided approach to career development.

## 🎥 Project Demo

**Watch the complete working demonstration of PathPilot AI:**

[▶️ View PathPilot AI – Working Demo](https://drive.google.com/file/d/1z79vn5r_HcgiyBqRRycEtcrLVE-e53Ss/view?usp=sharing)

---

## ✨ Key Features

### 1. Career Discovery
- Explore career opportunities across multiple domains.
- Browse available roles and their required skills.
- Discover career paths based on individual interests and profiles.

### 2. Skill Gap Analysis
- Compare existing skills with target-role requirements.
- Identify missing skills and areas that need improvement.
- Incorporate assessment performance into skill analysis.
- Highlight discrepancies between self-reported proficiency and assessment results.

### 3. Personalised Learning Roadmap
- Generate learning recommendations based on identified skill gaps.
- Prioritise skills that need improvement.
- Provide a structured direction for career preparation.

### 4. Practice Arena
- Role-specific assessments based on the selected career path.
- Multiple-choice questions (MCQs).
- Short-answer questions.
- Mock interview questions.
- Progressive assessment levels.
- Instant evaluation of objective questions.
- AI-powered feedback for written responses.

### 5. Progress Tracking
- Store assessment attempts and scores.
- Track performance across multiple attempts.
- Identify weak areas and monitor improvement.
- Use assessment feedback to support future skill-gap analysis and learning recommendations.

### 6. Profile Management
- Create and update student profiles.
- Maintain career interests, target roles, and skill information.
- Preserve assessment history while updating profile details.

---

## 🌐 Career Domains

PathPilot AI currently covers 12 career domains:

1. AI & Machine Learning
2. Data & Analytics
3. Software & IT
4. Cybersecurity
5. Cloud & Networking
6. Electronics & Electrical
7. Mechanical & Civil
8. Business & Management
9. Finance & Economics
10. Design & Creative Arts
11. Healthcare & Life Sciences
12. Science & Research

**Career database:** 37 career roles and 123 unique skills.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Interactive web application |
| Google Gemini API | AI-powered written-answer evaluation and feedback |
| SQLite | Profile and assessment data storage |
| JSON | Structured career and question data |
| Git & GitHub | Version control and project hosting |

---

## 📂 Project Structure

```text
PathPilot-AI/
│
├── AI_engine/
│   ├── __init__.py
│   ├── career_data.py
│   ├── assessment_engine.py
│   └── question_bank.py
│
├── database/
│   ├── __init__.py
│   └── db.py
│
├── .streamlit/
│   └── secrets.toml
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore

## ⚙️ Installation

### Prerequisites
- Python 3.10+
- Git
- Google Gemini API key

### 1. Clone the repository

```bash
git clone https://github.com/Harshi637/PathPilot-AI.git
cd PathPilot-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API key

Create `.streamlit/secrets.toml`:

```toml
GEMINI_API_KEY = "your_gemini_api_key"
```

Never commit your API key or secrets file to GitHub.

### 6. Run the application

```bash
streamlit run app.py
```

## 🔄 How It Works

1.Create a Profile: Enter educational details, career interests, existing skills, and target career roles.
2.Explore Careers: Browse career domains and understand the skills required for different roles.
3.Analyse Skills: Compare current proficiency with target-role requirements.
4.Build a Roadmap: Receive learning recommendations based on identified improvement areas.
5.Practise: Attempt MCQs, short-answer questions, and mock interviews.
6.Get Feedback: Receive objective scores and AI-generated feedback on written responses.
7.Track Progress: Review previous attempts, monitor scores, and identify areas requiring further practice.

## 💡 What Makes PathPilot AI Different?
PathPilot AI goes beyond simply recommending careers or displaying skill requirements.
It connects career exploration, skill-gap analysis, structured learning recommendations, and practical assessments into one continuous process.
Assessment results help identify areas where students need improvement, making career preparation more measurable and guided.
To reduce unnecessary API usage, objective questions are evaluated locally, while Gemini is used for written-response evaluation and feedback.

## 🔮 Future Enhancements

- Expanded career and skill database.
- More domain-specific assessment question banks.
- Improved adaptive assessments based on student performance.
- More detailed learning resources and course recommendations.
- Enhanced career analytics and progress visualisation.
- Resume analysis and career-readiness insights.

## 🎯 Vision

Our vision is to make career planning more structured, accessible, and practical for students.
PathPilot AI aims to help learners understand where they stand, identify where they need to improve, and take meaningful steps towards their career goals.

---

**Developed with ❤️ using Python, Streamlit, and Generative AI.**
