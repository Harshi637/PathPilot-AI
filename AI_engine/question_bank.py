
# Curated question bank for PathPilot AI.
# Questions are tagged by skill and difficulty.

MCQ_BANK = [
    {
        "skill": "Python",
        "difficulty": 1,
        "question": "Which Python data type is immutable?",
        "options": ["List", "Dictionary", "Tuple", "Set"],
        "answer": "Tuple",
        "explanation": "A tuple cannot be modified after creation."
    },
    {
        "skill": "Python",
        "difficulty": 1,
        "question": "What is the output of len([10, 20, 30])?",
        "options": ["2", "3", "4", "30"],
        "answer": "3",
        "explanation": "The list contains three elements."
    },
    {
        "skill": "Python",
        "difficulty": 2,
        "question": "Which structure is most suitable for fast membership checking?",
        "options": ["List", "Tuple", "Set", "String"],
        "answer": "Set",
        "explanation": "Sets provide average O(1) membership checking."
    },
    {
        "skill": "SQL",
        "difficulty": 1,
        "question": "Which SQL command retrieves records?",
        "options": ["INSERT", "UPDATE", "SELECT", "DELETE"],
        "answer": "SELECT",
        "explanation": "SELECT retrieves data from a table."
    },
    {
        "skill": "SQL",
        "difficulty": 1,
        "question": "Which clause filters grouped records?",
        "options": ["WHERE", "ORDER BY", "HAVING", "LIMIT"],
        "answer": "HAVING",
        "explanation": "HAVING filters groups after GROUP BY."
    },
    {
        "skill": "SQL",
        "difficulty": 2,
        "question": "Which JOIN returns all rows from the left table and matching rows from the right table?",
        "options": ["INNER JOIN", "LEFT JOIN", "CROSS JOIN", "SELF JOIN"],
        "answer": "LEFT JOIN",
        "explanation": "LEFT JOIN preserves all rows from the left table."
    },
    {
        "skill": "Statistics",
        "difficulty": 1,
        "question": "Which measure is most affected by extreme values?",
        "options": ["Median", "Mode", "Mean", "Quartile"],
        "answer": "Mean",
        "explanation": "Extreme values can pull the mean."
    },
    {
        "skill": "Statistics",
        "difficulty": 2,
        "question": "A dataset has a few extremely large values. Which measure better represents its typical value?",
        "options": ["Mean", "Median", "Range", "Variance"],
        "answer": "Median",
        "explanation": "The median is less sensitive to extreme values."
    },
    {
        "skill": "Pandas",
        "difficulty": 1,
        "question": "Which function reads a CSV file in Pandas?",
        "options": ["pd.open_csv()", "pd.read_csv()", "pd.load_csv()", "pd.csv_read()"],
        "answer": "pd.read_csv()",
        "explanation": "pd.read_csv() loads CSV data into a DataFrame."
    },
    {
        "skill": "Pandas",
        "difficulty": 2,
        "question": "Which method is useful for identifying missing values?",
        "options": ["drop()", "isnull()", "sort()", "rename()"],
        "answer": "isnull()",
        "explanation": "isnull() identifies missing values."
    },
    {
        "skill": "Machine Learning",
        "difficulty": 1,
        "question": "Which algorithm is commonly used for classification?",
        "options": ["Linear Regression", "Logistic Regression", "PCA", "Apriori"],
        "answer": "Logistic Regression",
        "explanation": "Logistic Regression is commonly used for classification."
    },
    {
        "skill": "Machine Learning",
        "difficulty": 1,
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
        "skill": "Machine Learning",
        "difficulty": 2,
        "question": "A model performs very well on training data but poorly on test data. What should you investigate first?",
        "options": [
            "Overfitting",
            "Underfitting",
            "Database indexing",
            "Data encryption"
        ],
        "answer": "Overfitting",
        "explanation": "A large training-test performance gap is a common sign of overfitting."
    },
    {
        "skill": "Linear Algebra",
        "difficulty": 1,
        "question": "What is the dimension of a matrix with 3 rows and 2 columns?",
        "options": ["2 × 3", "3 × 2", "3 × 3", "2 × 2"],
        "answer": "3 × 2",
        "explanation": "Matrix dimensions are rows × columns."
    },
    {
        "skill": "Generative AI",
        "difficulty": 1,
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
        "skill": "Generative AI",
        "difficulty": 2,
        "question": "What does RAG combine?",
        "options": [
            "Retrieval and generation",
            "Regression and graphs",
            "Robotics and gaming",
            "Ranking and grouping"
        ],
        "answer": "Retrieval and generation",
        "explanation": "RAG retrieves relevant information before generation."
    },
    {
        "skill": "Prompt Engineering",
        "difficulty": 1,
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
        "skill": "Embeddings",
        "difficulty": 1,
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
        "skill": "HTML/CSS",
        "difficulty": 1,
        "question": "Which HTML tag creates a hyperlink?",
        "options": ["<p>", "<a>", "<h1>", "<div>"],
        "answer": "<a>",
        "explanation": "The anchor tag creates hyperlinks."
    },
    {
        "skill": "JavaScript",
        "difficulty": 1,
        "question": "Which keyword declares a block-scoped variable?",
        "options": ["var", "let", "define", "int"],
        "answer": "let",
        "explanation": "let declares a block-scoped variable."
    },
    {
        "skill": "Git",
        "difficulty": 1,
        "question": "Which command records staged changes locally?",
        "options": ["git push", "git commit", "git clone", "git status"],
        "answer": "git commit",
        "explanation": "git commit records staged changes."
    },
    {
        "skill": "Linux",
        "difficulty": 1,
        "question": "Which command lists files in a directory?",
        "options": ["cd", "ls", "pwd", "mkdir"],
        "answer": "ls",
        "explanation": "ls lists files and directories."
    },
    {
        "skill": "Networking",
        "difficulty": 1,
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
        "skill": "Cybersecurity",
        "difficulty": 1,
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
        "skill": "Cloud Computing",
        "difficulty": 1,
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
        "skill": "UI/UX Design",
        "difficulty": 1,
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
        "skill": "Figma",
        "difficulty": 1,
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
        "skill": "Excel",
        "difficulty": 1,
        "question": "Which Excel function calculates an average?",
        "options": ["SUM()", "COUNT()", "AVERAGE()", "MAX()"],
        "answer": "AVERAGE()",
        "explanation": "AVERAGE() calculates the arithmetic mean."
    },
    {
        "skill": "Data Visualization",
        "difficulty": 1,
        "question": "Which chart is useful for showing trends over time?",
        "options": ["Pie chart", "Line chart", "Doughnut chart", "Table"],
        "answer": "Line chart",
        "explanation": "Line charts show changes over time."
    },
    {
        "skill": "Data Structures",
        "difficulty": 1,
        "question": "Which data structure follows LIFO?",
        "options": ["Queue", "Stack", "Tree", "Graph"],
        "answer": "Stack",
        "explanation": "A stack follows Last In, First Out."
    },
    {
        "skill": "Algorithms",
        "difficulty": 1,
        "question": "What is binary search time complexity on sorted data?",
        "options": ["O(n)", "O(log n)", "O(n²)", "O(1)"],
        "answer": "O(log n)",
        "explanation": "Binary search halves the search space each step."
    }
]


SHORT_ANSWER_BANK = {
    "Python": "Explain the difference between a list and a tuple. Give a practical use case for each.",
    "SQL": "Explain the difference between WHERE and HAVING with an example.",
    "Statistics": "Explain mean and median. When would you prefer the median?",
    "Pandas": "What is a DataFrame? Explain how you would handle missing values.",
    "Machine Learning": "Explain supervised and unsupervised learning with examples.",
    "Linear Algebra": "Why are matrices important in machine learning?",
    "Generative AI": "What is an LLM? Explain one limitation.",
    "Prompt Engineering": "What makes a prompt effective? Give an example.",
    "Embeddings": "What are embeddings, and how are they used in semantic search?",
    "RAG": "Explain the main stages of a RAG pipeline.",
    "HTML/CSS": "Explain the difference between HTML and CSS.",
    "JavaScript": "Explain the difference between let and const.",
    "Git": "Explain the difference between git commit and git push.",
    "Linux": "Explain the purpose of a Linux terminal and two useful commands.",
    "Networking": "Explain the difference between an IP address and a domain name.",
    "Cybersecurity": "What is phishing, and how can it be identified?",
    "Cloud Computing": "Explain cloud computing and give two examples of services.",
    "UI/UX Design": "Explain the difference between UI and UX.",
    "Figma": "What is a reusable component in Figma?",
    "Excel": "Explain sorting and filtering in Excel.",
    "Data Visualization": "How would you choose a chart for comparing categories?",
    "Data Structures": "Explain the difference between a stack and a queue.",
    "Algorithms": "Explain binary search and its prerequisite."
}


INTERVIEW_BANK = {
    "AI/ML Engineer": [
        "Explain a machine learning project you have worked on.",
        "How would you handle missing values in a dataset?",
        "What is overfitting, and how would you reduce it?",
        "How would you explain model performance to a non-technical person?"
    ],
    "Generative AI Engineer": [
        "Explain how a RAG-based application works.",
        "What are embeddings, and why are they useful?",
        "How would you reduce hallucinations in an LLM application?",
        "Describe a GenAI project and a challenge you faced."
    ],
    "Data Scientist": [
        "How would you approach a dataset with many missing values?",
        "Explain classification and regression.",
        "How would you detect overfitting?",
        "How would you communicate an analytical finding?"
    ],
    "Data Analyst": [
        "How would you investigate a sudden drop in monthly sales?",
        "Explain a SQL JOIN and when you would use it.",
        "How would you choose a chart for business data?",
        "How would you explain an insight to a manager?"
    ],
    "Software Developer": [
        "Describe a software project you have built.",
        "How would you debug an unexpected program result?",
        "Explain the difference between a stack and a queue.",
        "How would you learn an unfamiliar programming language?"
    ],
    "Web Developer": [
        "Explain how a browser loads a web page.",
        "What is the difference between frontend and backend?",
        "How would you make a website responsive?",
        "Describe a web project you have built."
    ],
    "Cybersecurity Analyst": [
        "How would you investigate a suspicious login attempt?",
        "What is phishing, and how would you reduce the risk?",
        "Why are logs important during an investigation?",
        "How would you explain a security risk to a user?"
    ],
    "Cloud Engineer": [
        "What problems does cloud computing solve?",
        "How would you investigate an unavailable application?",
        "Explain the purpose of cloud storage.",
        "What would you consider before deploying an application?"
    ],
    "UI/UX Designer": [
        "How would you improve a confusing login screen?",
        "What is the purpose of a user persona?",
        "Explain your process from wireframe to prototype.",
        "How would you use feedback to improve a design?"
    ]
}
