
MCQ_BANK = {
    "Python": [
        {
            "question": "Which Python data type is immutable?",
            "options": ["List", "Dictionary", "Tuple", "Set"],
            "answer": "Tuple",
            "explanation": "Tuples cannot be modified after creation."
        },
        {
            "question": "What does len([1, 2, 3]) return?",
            "options": ["2", "3", "4", "1"],
            "answer": "3",
            "explanation": "The list contains three elements."
        }
    ],
    "Java": [
        {
            "question": "Which keyword is used to inherit a class in Java?",
            "options": ["implements", "extends", "inherits", "super"],
            "answer": "extends",
            "explanation": "The extends keyword establishes class inheritance."
        },
        {
            "question": "Which method is the entry point of a Java application?",
            "options": ["start()", "run()", "main()", "init()"],
            "answer": "main()",
            "explanation": "Java applications begin execution from the main method."
        }
    ],
    "Data Structures": [
        {
            "question": "Which data structure follows LIFO?",
            "options": ["Queue", "Stack", "Tree", "Graph"],
            "answer": "Stack",
            "explanation": "A stack follows Last In, First Out."
        },
        {
            "question": "Which data structure follows FIFO?",
            "options": ["Stack", "Queue", "Heap", "Tree"],
            "answer": "Queue",
            "explanation": "A queue follows First In, First Out."
        }
    ],
    "Algorithms": [
        {
            "question": "What is the time complexity of binary search?",
            "options": ["O(n)", "O(log n)", "O(nÂ²)", "O(1)"],
            "answer": "O(log n)",
            "explanation": "Binary search halves the search space at each step."
        },
        {
            "question": "Which algorithmic technique solves problems by dividing them into smaller subproblems?",
            "options": [
                "Brute force",
                "Divide and conquer",
                "Linear search",
                "Randomisation"
            ],
            "answer": "Divide and conquer",
            "explanation": "Divide and conquer breaks a problem into smaller subproblems."
        }
    ],
    "SQL": [
        {
            "question": "Which SQL command retrieves records?",
            "options": ["INSERT", "UPDATE", "SELECT", "DELETE"],
            "answer": "SELECT",
            "explanation": "SELECT retrieves data from a database."
        },
        {
            "question": "Which clause filters grouped records?",
            "options": ["WHERE", "ORDER BY", "HAVING", "LIMIT"],
            "answer": "HAVING",
            "explanation": "HAVING filters groups after GROUP BY."
        }
    ],
    "Git": [
        {
            "question": "Which command records staged changes locally?",
            "options": ["git push", "git commit", "git clone", "git pull"],
            "answer": "git commit",
            "explanation": "git commit creates a local commit."
        },
        {
            "question": "Which command downloads a remote repository?",
            "options": ["git clone", "git status", "git add", "git log"],
            "answer": "git clone",
            "explanation": "git clone creates a local copy of a remote repository."
        }
    ],
    "Statistics": [
        {
            "question": "Which measure is most affected by extreme values?",
            "options": ["Median", "Mode", "Mean", "Quartile"],
            "answer": "Mean",
            "explanation": "Extreme values can pull the mean."
        },
        {
            "question": "What does standard deviation measure?",
            "options": [
                "Central value",
                "Data spread",
                "Most frequent value",
                "Sample size"
            ],
            "answer": "Data spread",
            "explanation": "Standard deviation measures the spread of values around the mean."
        }
    ],
    "Machine Learning": [
        {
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
            "question": "What is overfitting?",
            "options": [
                "Poor performance on training data",
                "Memorising training data and generalising poorly",
                "Using no model parameters",
                "Using too little data"
            ],
            "answer": "Memorising training data and generalising poorly",
            "explanation": "An overfitted model performs poorly on unseen data."
        }
    ],
    "Linear Algebra": [
        {
            "question": "What is the dimension of a matrix with 3 rows and 2 columns?",
            "options": ["2 Ã— 3", "3 Ã— 2", "3 Ã— 3", "2 Ã— 2"],
            "answer": "3 Ã— 2",
            "explanation": "Matrix dimensions are written as rows Ã— columns."
        },
        {
            "question": "When can two matrices be multiplied?",
            "options": [
                "Both must be square",
                "Columns of the first equal rows of the second",
                "Both must have the same dimensions",
                "Both must be diagonal"
            ],
            "answer": "Columns of the first equal rows of the second",
            "explanation": "The inner dimensions must match."
        }
    ],
    "Pandas": [
        {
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
            "question": "Which attribute returns DataFrame dimensions?",
            "options": [".size", ".shape", ".columns", ".index"],
            "answer": ".shape",
            "explanation": "shape returns the number of rows and columns."
        }
    ],
    "NumPy": [
        {
            "question": "Which NumPy function creates an array?",
            "options": ["np.array()", "np.list()", "np.create()", "np.data()"],
            "answer": "np.array()",
            "explanation": "np.array() creates a NumPy array."
        },
        {
            "question": "Which attribute gives the dimensions of a NumPy array?",
            "options": ["size", "shape", "length", "columns"],
            "answer": "shape",
            "explanation": "The shape attribute gives the size along each dimension."
        }
    ],
    "Generative AI": [
        {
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
            "question": "What does RAG combine?",
            "options": [
                "Retrieval and generation",
                "Regression and graphs",
                "Robotics and gaming",
                "Ranking and grouping"
            ],
            "answer": "Retrieval and generation",
            "explanation": "RAG retrieves relevant information before generation."
        }
    ],
    "Prompt Engineering": [
        {
            "question": "Which is generally the most effective prompt?",
            "options": [
                "Do something useful",
                "Explain Python",
                "Explain Python loops with two beginner-friendly examples",
                "Write anything"
            ],
            "answer": "Explain Python loops with two beginner-friendly examples",
            "explanation": "Specific instructions usually produce more relevant responses."
        },
        {
            "question": "What is the purpose of providing context in a prompt?",
            "options": [
                "Increase ambiguity",
                "Help the model understand the task",
                "Disable the model",
                "Replace the output format"
            ],
            "answer": "Help the model understand the task",
            "explanation": "Context helps guide the model towards a relevant response."
        }
    ],
    "Embeddings": [
        {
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
            "question": "What are embeddings commonly used for?",
            "options": [
                "Semantic similarity search",
                "Changing screen brightness",
                "Compiling source code",
                "Formatting spreadsheets"
            ],
            "answer": "Semantic similarity search",
            "explanation": "Embedding vectors help compare semantic similarity."
        }
    ],
    "RAG": [
        {
            "question": "What is the main purpose of retrieval in RAG?",
            "options": [
                "Find relevant external information",
                "Delete the user prompt",
                "Train a new operating system",
                "Compress images"
            ],
            "answer": "Find relevant external information",
            "explanation": "Retrieval finds relevant context for the language model."
        },
        {
            "question": "Which component typically stores document embeddings?",
            "options": [
                "Vector database",
                "Text editor",
                "Image viewer",
                "Compiler"
            ],
            "answer": "Vector database",
            "explanation": "Vector databases store and retrieve embedding vectors."
        }
    ],
    "HTML/CSS": [
        {
            "question": "Which HTML tag creates a hyperlink?",
            "options": ["<p>", "<a>", "<h1>", "<div>"],
            "answer": "<a>",
            "explanation": "The anchor tag creates hyperlinks."
        },
        {
            "question": "What is the primary purpose of CSS?",
            "options": [
                "Style web pages",
                "Store database records",
                "Compile Python",
                "Manage servers"
            ],
            "answer": "Style web pages",
            "explanation": "CSS controls the presentation of web pages."
        }
    ],
    "JavaScript": [
        {
            "question": "Which keyword declares a block-scoped variable?",
            "options": ["var", "let", "define", "int"],
            "answer": "let",
            "explanation": "let declares a block-scoped variable."
        },
        {
            "question": "Which operator checks strict equality in JavaScript?",
            "options": ["=", "==", "===", "!="],
            "answer": "===",
            "explanation": "=== checks equality without type coercion."
        }
    ],
    "Linux": [
        {
            "question": "Which command lists files in a directory?",
            "options": ["cd", "ls", "pwd", "mkdir"],
            "answer": "ls",
            "explanation": "ls lists files and directories."
        },
        {
            "question": "Which command displays the current directory?",
            "options": ["pwd", "ls", "touch", "rm"],
            "answer": "pwd",
            "explanation": "pwd prints the current working directory."
        }
    ],
    "Networking": [
        {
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
            "question": "Which protocol is commonly used to load secure websites?",
            "options": ["HTTP", "HTTPS", "FTP", "SMTP"],
            "answer": "HTTPS",
            "explanation": "HTTPS secures web communication using encryption."
        }
    ],
    "Cybersecurity": [
        {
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
            "question": "What is multi-factor authentication?",
            "options": [
                "Using multiple verification factors",
                "Using one short password",
                "Sharing account credentials",
                "Disabling account security"
            ],
            "answer": "Using multiple verification factors",
            "explanation": "MFA requires more than one form of verification."
        }
    ],
    "Cloud Computing": [
        {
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
            "question": "Which is an example of cloud storage?",
            "options": ["Object storage", "CPU cache", "RAM register", "Local variable"],
            "answer": "Object storage",
            "explanation": "Object storage is commonly used to store data in cloud platforms."
        }
    ],
    "UI/UX Design": [
        {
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
            "question": "What is a wireframe?",
            "options": [
                "A basic layout of an interface",
                "A database query",
                "A programming language",
                "A network protocol"
            ],
            "answer": "A basic layout of an interface",
            "explanation": "Wireframes show the structure of a screen."
        }
    ],
    "Figma": [
        {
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
            "question": "What is a component in Figma?",
            "options": [
                "A reusable design element",
                "A database server",
                "A Python package",
                "A network address"
            ],
            "answer": "A reusable design element",
            "explanation": "Components allow design elements to be reused."
        }
    ],
    "Excel": [
        {
            "question": "Which Excel function calculates an average?",
            "options": ["SUM()", "COUNT()", "AVERAGE()", "MAX()"],
            "answer": "AVERAGE()",
            "explanation": "AVERAGE() calculates the arithmetic mean."
        },
        {
            "question": "Which feature arranges data in a chosen order?",
            "options": ["Sort", "Filter", "Merge", "Wrap Text"],
            "answer": "Sort",
            "explanation": "Sorting arranges records by selected values."
        }
    ],
    "Data Visualization": [
        {
            "question": "Which chart is useful for showing trends over time?",
            "options": ["Pie chart", "Line chart", "Doughnut chart", "Table"],
            "answer": "Line chart",
            "explanation": "Line charts show changes over time."
        },
        {
            "question": "Which chart is commonly used to compare categories?",
            "options": ["Bar chart", "Scatter plot", "Map", "Gauge"],
            "answer": "Bar chart",
            "explanation": "Bar charts make category comparisons clear."
        }
    ],
}

SHORT_BANK = {
    "Python": "Explain the difference between a list and a tuple. Give one use case for each.",
    "Java": "Explain the difference between a class and an object in Java.",
    "Data Structures": "Explain the difference between a stack and a queue with examples.",
    "Algorithms": "Explain binary search and state the condition required to use it.",
    "SQL": "Explain the difference between WHERE and HAVING with an example.",
    "Statistics": "Explain mean, median and standard deviation.",
    "Machine Learning": "Explain supervised and unsupervised learning with examples.",
    "Linear Algebra": "What is a matrix, and why is matrix multiplication useful in machine learning?",
    "Pandas": "What is a Pandas DataFrame? Explain two operations performed on it.",
    "NumPy": "What is a NumPy array? How is it useful in numerical computing?",
    "Generative AI": "What is a Large Language Model? Explain one limitation.",
    "Prompt Engineering": "What makes a prompt effective? Give an example.",
    "Embeddings": "What are embeddings, and how do they help semantic search?",
    "RAG": "Explain the main stages in a Retrieval-Augmented Generation pipeline.",
    "Git": "Explain the difference between git commit and git push.",
    "HTML/CSS": "Explain the difference between HTML and CSS.",
    "JavaScript": "Explain the difference between let, const and var.",
    "Linux": "Explain the purpose of a Linux terminal and give two useful commands.",
    "Networking": "Explain the difference between an IP address and a domain name.",
    "Cybersecurity": "What is phishing, and how can a user identify it?",
    "Cloud Computing": "Explain cloud computing and give two examples of cloud services.",
    "UI/UX Design": "Explain the difference between UI design and UX design.",
    "Figma": "What is a component in Figma, and why is it useful?",
    "Excel": "Explain sorting and filtering in Excel.",
    "Data Visualization": "How would you choose an appropriate chart for comparing categories?",
}

INTERVIEW_BANK = {
    "Python": "Describe a Python project you have built. What challenges did you face?",
    "Java": "How would you design a simple Java application using object-oriented principles?",
    "Data Structures": "How would you choose an appropriate data structure for a given problem?",
    "Algorithms": "Explain how you would analyse the efficiency of an algorithm.",
    "SQL": "How would you investigate a slow SQL query?",
    "Statistics": "How would you explain a statistical finding to a non-technical stakeholder?",
    "Machine Learning": "How would you detect and reduce overfitting in a model?",
    "Linear Algebra": "Where do vectors and matrices appear in machine learning?",
    "Pandas": "How would you clean a dataset using Pandas?",
    "NumPy": "When would you use NumPy instead of ordinary Python lists?",
    "Generative AI": "Describe a GenAI application and how you would reduce hallucinations.",
    "Prompt Engineering": "How would you improve an unreliable prompt?",
    "Embeddings": "How would you design a semantic search feature using embeddings?",
    "RAG": "Explain how you would build a RAG-based question-answering application.",
    "Git": "How would you resolve a merge conflict in a team project?",
    "HTML/CSS": "How would you make a web page responsive?",
    "JavaScript": "How would you debug a JavaScript function that returns an unexpected result?",
    "Linux": "How would you investigate a process consuming too many system resources?",
    "Networking": "How would you troubleshoot a website that cannot be reached?",
    "Cybersecurity": "How would you investigate a suspicious login attempt?",
    "Cloud Computing": "What factors would you consider before deploying an application to the cloud?",
    "UI/UX Design": "How would you improve the usability of a confusing login screen?",
    "Figma": "Explain your process from wireframe to interactive prototype.",
    "Excel": "How would you analyse a spreadsheet containing thousands of records?",
    "Data Visualization": "How would you present a complex dataset to a non-technical audience?",
}


# ==================================================
# WRITTEN QUESTION VARIATIONS
# ==================================================

# Each skill gets three different prompts.
# The original curated question remains the first one.

SHORT_VARIANTS = {
    skill: [
        prompt,
        f"How would you apply {skill} to solve a practical problem in a project? Describe the steps you would take.",
        f"What is one common mistake or challenge when working with {skill}, and how would you identify and prevent it?",
    ]
    for skill, prompt in SHORT_BANK.items()
}


INTERVIEW_VARIANTS = {
    skill: [
        prompt,
        f"Imagine a project using {skill} is not producing the expected result. How would you investigate the problem and explain your approach to your team?",
        f"Tell me about a decision you would make when using {skill}. What alternatives would you consider, and how would you justify your choice?",
    ]
    for skill, prompt in INTERVIEW_BANK.items()
}
