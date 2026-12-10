
# AI_engine/question_bank.py

# difficulty:
# 0 = Initial
# 1 = Beginner
# 2 = Intermediate
# 3 = Advanced

MCQ_BANK = {
    "Python": [
        {
            "question": "Which of the following Python data types is immutable?",
            "options": ["List", "Dictionary", "Set", "Tuple"],
            "answer": "Tuple",
            "explanation": "A tuple cannot be modified after creation.",
            "difficulty": 0,
        },
        {
            "question": "What is the output of len([10, 20, 30])?",
            "options": ["2", "3", "4", "30"],
            "answer": "3",
            "explanation": "The list contains three elements.",
            "difficulty": 0,
        },
        {
            "question": "What is the main purpose of a Python decorator?",
            "options": [
                "To modify or extend a function's behaviour",
                "To delete a function",
                "To convert Python into machine code",
                "To create a database",
            ],
            "answer": "To modify or extend a function's behaviour",
            "explanation": "Decorators wrap functions to add behaviour without changing their original implementation.",
            "difficulty": 1,
        },
        {
            "question": "What is the average time complexity of dictionary lookup in Python?",
            "options": ["O(1)", "O(n)", "O(log n)", "O(n²)"],
            "answer": "O(1)",
            "explanation": "Python dictionaries use hash tables, giving average constant-time lookup.",
            "difficulty": 2,
        },
        {
            "question": "What is the purpose of Python's GIL in standard CPython?",
            "options": [
                "It allows only one thread to execute Python bytecode at a time",
                "It guarantees parallel execution of all threads",
                "It manages database connections",
                "It automatically distributes tasks across computers",
            ],
            "answer": "It allows only one thread to execute Python bytecode at a time",
            "explanation": "The Global Interpreter Lock limits simultaneous execution of Python bytecode by threads in standard CPython.",
            "difficulty": 3,
        },
    ],

    "Data Structures": [
        {
            "question": "Which data structure follows the LIFO principle?",
            "options": ["Queue", "Stack", "Tree", "Graph"],
            "answer": "Stack",
            "explanation": "A stack follows Last In, First Out.",
            "difficulty": 0,
        },
        {
            "question": "Which data structure is commonly used for implementing a queue?",
            "options": ["FIFO structure", "LIFO structure", "Binary search tree", "Heap only"],
            "answer": "FIFO structure",
            "explanation": "A queue follows First In, First Out.",
            "difficulty": 1,
        },
        {
            "question": "What is the average search time in a hash table?",
            "options": ["O(1)", "O(n)", "O(log n)", "O(n log n)"],
            "answer": "O(1)",
            "explanation": "Hash tables provide average constant-time search.",
            "difficulty": 2,
        },
        {
            "question": "Which data structure is most suitable for repeatedly retrieving the smallest element?",
            "options": ["Stack", "Queue", "Min-heap", "Linked list"],
            "answer": "Min-heap",
            "explanation": "A min-heap keeps the smallest element at its root.",
            "difficulty": 3,
        },
    ],

    "Algorithms": [
        {
            "question": "Which algorithm is commonly used to find the shortest path in an unweighted graph?",
            "options": ["DFS", "BFS", "Merge Sort", "Quick Sort"],
            "answer": "BFS",
            "explanation": "BFS explores vertices level by level and finds shortest paths in unweighted graphs.",
            "difficulty": 0,
        },
        {
            "question": "What is the time complexity of binary search on a sorted array?",
            "options": ["O(n)", "O(log n)", "O(n²)", "O(1)"],
            "answer": "O(log n)",
            "explanation": "Binary search halves the search space at every step.",
            "difficulty": 1,
        },
        {
            "question": "Which technique solves a problem by dividing it into smaller subproblems?",
            "options": ["Greedy only", "Divide and conquer", "Linear search", "Brute force only"],
            "answer": "Divide and conquer",
            "explanation": "Divide and conquer divides a problem, solves subproblems, and combines their results.",
            "difficulty": 2,
        },
        {
            "question": "Which algorithmic technique is particularly useful when subproblems overlap?",
            "options": ["Dynamic programming", "Selection sort", "Linear search", "Simple recursion without memoization"],
            "answer": "Dynamic programming",
            "explanation": "Dynamic programming stores solutions to overlapping subproblems to avoid repeated computation.",
            "difficulty": 3,
        },
    ],

    "Statistics": [
        {
            "question": "Which measure represents the middle value of an ordered dataset?",
            "options": ["Mean", "Median", "Variance", "Range"],
            "answer": "Median",
            "explanation": "The median is the middle value after sorting the observations.",
            "difficulty": 0,
        },
        {
            "question": "What does standard deviation measure?",
            "options": [
                "Spread of data around the mean",
                "Number of observations",
                "The largest value only",
                "The sum of all values",
            ],
            "answer": "Spread of data around the mean",
            "explanation": "Standard deviation measures how dispersed values are around the mean.",
            "difficulty": 1,
        },
        {
            "question": "What does a p-value represent in hypothesis testing?",
            "options": [
                "Probability of the observed data, or more extreme data, under the null hypothesis",
                "Probability that the alternative hypothesis is true",
                "The size of the dataset",
                "The model's accuracy",
            ],
            "answer": "Probability of the observed data, or more extreme data, under the null hypothesis",
            "explanation": "A p-value is calculated assuming the null hypothesis is true.",
            "difficulty": 2,
        },
        {
            "question": "What is the main purpose of a confidence interval?",
            "options": [
                "To provide a range of plausible values for a population parameter",
                "To guarantee the exact population mean",
                "To eliminate sampling error",
                "To measure classification accuracy",
            ],
            "answer": "To provide a range of plausible values for a population parameter",
            "explanation": "A confidence interval gives a range constructed using a specified confidence procedure.",
            "difficulty": 3,
        },
    ],

    "Linear Algebra": [
        {
            "question": "What is a matrix?",
            "options": [
                "A rectangular arrangement of numbers",
                "A single scalar value",
                "A sorting algorithm",
                "A probability distribution",
            ],
            "answer": "A rectangular arrangement of numbers",
            "explanation": "A matrix arranges values in rows and columns.",
            "difficulty": 0,
        },
        {
            "question": "What is the dot product of two vectors?",
            "options": [
                "A scalar obtained by multiplying corresponding components and summing",
                "Always a matrix",
                "The difference between vector lengths",
                "The largest component",
            ],
            "answer": "A scalar obtained by multiplying corresponding components and summing",
            "explanation": "The dot product is the sum of products of corresponding vector components.",
            "difficulty": 1,
        },
        {
            "question": "What does an eigenvector represent for a square matrix?",
            "options": [
                "A non-zero vector whose direction is unchanged by the transformation",
                "A vector that must contain only zeros",
                "A matrix with one row",
                "A vector that always has unit length",
            ],
            "answer": "A non-zero vector whose direction is unchanged by the transformation",
            "explanation": "A matrix maps an eigenvector to a scalar multiple of itself.",
            "difficulty": 2,
        },
        {
            "question": "Why is Singular Value Decomposition useful in machine learning?",
            "options": [
                "It can reduce dimensionality and reveal low-rank structure",
                "It guarantees perfect predictions",
                "It replaces all data preprocessing",
                "It converts every dataset into categorical values",
            ],
            "answer": "It can reduce dimensionality and reveal low-rank structure",
            "explanation": "SVD decomposes a matrix and can be used for dimensionality reduction and latent structure analysis.",
            "difficulty": 3,
        },
    ],

    "NumPy": [
        {
            "question": "Which NumPy function creates an array?",
            "options": ["np.array()", "np.table()", "np.list()", "np.frame()"],
            "answer": "np.array()",
            "explanation": "np.array() creates a NumPy ndarray.",
            "difficulty": 0,
        },
        {
            "question": "What does the shape attribute of a NumPy array return?",
            "options": [
                "Dimensions of the array",
                "Only the largest element",
                "The array's data type",
                "The sum of its elements",
            ],
            "answer": "Dimensions of the array",
            "explanation": "The shape attribute returns the size along each dimension.",
            "difficulty": 1,
        },
        {
            "question": "What is broadcasting in NumPy?",
            "options": [
                "A mechanism for operations on arrays with compatible shapes",
                "A method for sorting arrays",
                "A way to save arrays as images",
                "A method for deleting dimensions",
            ],
            "answer": "A mechanism for operations on arrays with compatible shapes",
            "explanation": "Broadcasting allows compatible arrays of different shapes to participate in element-wise operations.",
            "difficulty": 2,
        },
        {
            "question": "Which operation can compute the matrix product of two compatible arrays?",
            "options": ["np.matmul()", "np.sort()", "np.unique()", "np.reshape()"],
            "answer": "np.matmul()",
            "explanation": "np.matmul() performs matrix multiplication.",
            "difficulty": 3,
        },
    ],

    "Pandas": [
        {
            "question": "Which Pandas structure represents a two-dimensional labelled table?",
            "options": ["Series", "DataFrame", "Tuple", "Array"],
            "answer": "DataFrame",
            "explanation": "A DataFrame is a two-dimensional labelled data structure.",
            "difficulty": 0,
        },
        {
            "question": "Which method is commonly used to inspect the first rows of a DataFrame?",
            "options": ["head()", "tailonly()", "start()", "firstrow()"],
            "answer": "head()",
            "explanation": "head() returns the first rows of a DataFrame.",
            "difficulty": 1,
        },
        {
            "question": "Which Pandas operation combines rows based on matching keys?",
            "options": ["merge()", "sort_values()", "describe()", "dropna()"],
            "answer": "merge()",
            "explanation": "merge() performs database-style joins between DataFrames.",
            "difficulty": 2,
        },
        {
            "question": "Why might vectorized Pandas operations be preferable to row-wise apply operations?",
            "options": [
                "They often use optimized array operations and reduce Python-level overhead",
                "They always use less memory",
                "They guarantee no missing values",
                "They automatically train machine learning models",
            ],
            "answer": "They often use optimized array operations and reduce Python-level overhead",
            "explanation": "Vectorized operations often execute more efficiently than Python-level row-wise processing.",
            "difficulty": 3,
        },
    ],

    "Machine Learning": [
        {
            "question": "Which algorithm is commonly used for binary classification?",
            "options": ["Linear Regression", "Logistic Regression", "K-Means", "PCA"],
            "answer": "Logistic Regression",
            "explanation": "Logistic Regression estimates probabilities for classification tasks.",
            "difficulty": 0,
        },
        {
            "question": "What is overfitting?",
            "options": [
                "A model performs well on training data but poorly on unseen data",
                "A model cannot learn patterns",
                "A model always predicts the same value",
                "A dataset contains no features",
            ],
            "answer": "A model performs well on training data but poorly on unseen data",
            "explanation": "Overfitting occurs when a model learns training-specific patterns that do not generalize.",
            "difficulty": 1,
        },
        {
            "question": "Why is a separate validation set useful?",
            "options": [
                "To tune model choices without using the final test set",
                "To replace the training data",
                "To guarantee zero bias",
                "To remove all outliers",
            ],
            "answer": "To tune model choices without using the final test set",
            "explanation": "Validation data helps compare models and tune hyperparameters while preserving a final test set.",
            "difficulty": 2,
        },
        {
            "question": "What is data leakage?",
            "options": [
                "When information unavailable at prediction time improperly influences model training or evaluation",
                "When a dataset is stored in a CSV file",
                "When a model uses regularization",
                "When features are normalized",
            ],
            "answer": "When information unavailable at prediction time improperly influences model training or evaluation",
            "explanation": "Leakage gives a model access to information it would not legitimately have when making real predictions.",
            "difficulty": 3,
        },
    ],

    "Deep Learning": [
        {
            "question": "What is an artificial neuron inspired by?",
            "options": [
                "A simplified model of a biological neuron",
                "A database table",
                "A sorting procedure",
                "A computer network cable",
            ],
            "answer": "A simplified model of a biological neuron",
            "explanation": "Artificial neurons are simplified computational units inspired by biological neurons.",
            "difficulty": 0,
        },
        {
            "question": "What is the role of an activation function?",
            "options": [
                "To introduce non-linearity into a neural network",
                "To store training datasets",
                "To remove all model parameters",
                "To split data into CSV files",
            ],
            "answer": "To introduce non-linearity into a neural network",
            "explanation": "Activation functions allow neural networks to learn non-linear relationships.",
            "difficulty": 1,
        },
        {
            "question": "What does backpropagation calculate?",
            "options": [
                "Gradients of the loss with respect to model parameters",
                "The number of training samples",
                "The accuracy of the test set only",
                "The dimensions of the input image",
            ],
            "answer": "Gradients of the loss with respect to model parameters",
            "explanation": "Backpropagation applies the chain rule to calculate gradients used in optimization.",
            "difficulty": 2,
        },
        {
            "question": "What problem does gradient clipping help address?",
            "options": [
                "Exploding gradients",
                "Missing labels",
                "Duplicate database rows",
                "Incorrect image formats",
            ],
            "answer": "Exploding gradients",
            "explanation": "Gradient clipping limits gradient magnitude to help stabilize training.",
            "difficulty": 3,
        },
    ],

    "Generative AI": [
        {
            "question": "What is the main purpose of Generative AI?",
            "options": [
                "To generate new content based on learned patterns",
                "Only to sort existing records",
                "Only to delete duplicate data",
                "To replace operating systems",
            ],
            "answer": "To generate new content based on learned patterns",
            "explanation": "Generative AI models learn patterns from data and produce new content.",
            "difficulty": 0,
        },
        {
            "question": "What is a Large Language Model primarily trained to do?",
            "options": [
                "Predict and generate sequences of tokens",
                "Execute SQL queries only",
                "Compress image files only",
                "Manage computer hardware",
            ],
            "answer": "Predict and generate sequences of tokens",
            "explanation": "Many LLMs are trained using token prediction objectives.",
            "difficulty": 1,
        },
        {
            "question": "What is hallucination in an LLM?",
            "options": [
                "A confident-sounding response containing unsupported or incorrect information",
                "A model refusing every question",
                "A model running out of memory",
                "A prompt with multiple paragraphs",
            ],
            "answer": "A confident-sounding response containing unsupported or incorrect information",
            "explanation": "Hallucination refers to generated claims that are not grounded in reliable information.",
            "difficulty": 2,
        },
        {
            "question": "Why can temperature affect LLM output?",
            "options": [
                "It changes the randomness of token selection",
                "It changes the model's training dataset",
                "It updates the model weights automatically",
                "It changes the input language",
            ],
            "answer": "It changes the randomness of token selection",
            "explanation": "Temperature influences the probability distribution used during token sampling.",
            "difficulty": 3,
        },
    ],

    "Prompt Engineering": [
        {
            "question": "What is a prompt in a generative AI system?",
            "options": [
                "An input instruction or context given to a model",
                "A model's training hardware",
                "A database backup",
                "A programming language compiler",
            ],
            "answer": "An input instruction or context given to a model",
            "explanation": "A prompt provides instructions or context that guide model output.",
            "difficulty": 0,
        },
        {
            "question": "Why should a prompt specify the expected output format?",
            "options": [
                "To make responses more consistent and usable",
                "To increase the model's parameter count",
                "To retrain the model",
                "To eliminate the need for input data",
            ],
            "answer": "To make responses more consistent and usable",
            "explanation": "Output constraints help produce structured and predictable responses.",
            "difficulty": 1,
        },
        {
            "question": "What is few-shot prompting?",
            "options": [
                "Providing examples in the prompt to guide the model",
                "Training a model from scratch",
                "Removing context from a prompt",
                "Using only one output token",
            ],
            "answer": "Providing examples in the prompt to guide the model",
            "explanation": "Few-shot prompting demonstrates the desired task through examples.",
            "difficulty": 2,
        },
        {
            "question": "What is a useful way to reduce unreliable structured outputs from an LLM?",
            "options": [
                "Use a schema or constrained output format and validate the response",
                "Remove all instructions",
                "Increase the prompt length without structure",
                "Assume every response is valid JSON",
            ],
            "answer": "Use a schema or constrained output format and validate the response",
            "explanation": "Constrained formats and validation help detect malformed or incomplete outputs.",
            "difficulty": 3,
        },
    ],

    "Embeddings": [
        {
            "question": "What is a text embedding?",
            "options": [
                "A numerical vector representing text",
                "A PDF document",
                "A database password",
                "A programming language",
            ],
            "answer": "A numerical vector representing text",
            "explanation": "Embeddings represent text as numerical vectors that capture useful semantic information.",
            "difficulty": 0,
        },
        {
            "question": "Which measure is commonly used to compare embedding similarity?",
            "options": ["Cosine similarity", "File size", "Page count", "CPU temperature"],
            "answer": "Cosine similarity",
            "explanation": "Cosine similarity compares the direction of two vectors.",
            "difficulty": 1,
        },
        {
            "question": "Why can semantically similar sentences have nearby embeddings?",
            "options": [
                "The embedding model maps related meanings to similar vector representations",
                "They always contain the same number of characters",
                "They use the same punctuation",
                "They are stored in the same file",
            ],
            "answer": "The embedding model maps related meanings to similar vector representations",
            "explanation": "Embedding models learn representations that place semantically related text near one another.",
            "difficulty": 2,
        },
        {
            "question": "What is an important consideration when comparing embeddings from different models?",
            "options": [
                "Their vector spaces may not be directly compatible",
                "They always have identical dimensions",
                "They always use identical tokenization",
                "They can always be compared without normalization",
            ],
            "answer": "Their vector spaces may not be directly compatible",
            "explanation": "Different embedding models can produce representations in different spaces and dimensions.",
            "difficulty": 3,
        },
    ],

    "Vector Databases": [
        {
            "question": "What is a vector database commonly used for?",
            "options": [
                "Storing and searching vector embeddings",
                "Compiling source code",
                "Editing video files",
                "Managing computer drivers",
            ],
            "answer": "Storing and searching vector embeddings",
            "explanation": "Vector databases support storage and similarity search over vector representations.",
            "difficulty": 0,
        },
        {
            "question": "What does nearest-neighbour search retrieve?",
            "options": [
                "Vectors most similar to a query vector",
                "The oldest database records",
                "Only records with identical text",
                "The largest files",
            ],
            "answer": "Vectors most similar to a query vector",
            "explanation": "Nearest-neighbour search finds vectors close to a query under a chosen distance or similarity measure.",
            "difficulty": 1,
        },
        {
            "question": "Why are approximate nearest-neighbour indexes useful?",
            "options": [
                "They can reduce search time for large vector collections",
                "They guarantee exact results in every case",
                "They eliminate the need for embeddings",
                "They automatically generate text",
            ],
            "answer": "They can reduce search time for large vector collections",
            "explanation": "ANN indexes trade some exactness for faster retrieval at scale.",
            "difficulty": 2,
        },
        {
            "question": "What is a common trade-off when tuning an ANN index?",
            "options": [
                "Search accuracy, latency, and memory usage",
                "Font size and page layout",
                "Programming language and file extension",
                "Screen resolution and brightness",
            ],
            "answer": "Search accuracy, latency, and memory usage",
            "explanation": "ANN index configuration often balances recall, query speed, and resource consumption.",
            "difficulty": 3,
        },
    ],

    "RAG": [
        {
            "question": "What does RAG stand for?",
            "options": [
                "Retrieval-Augmented Generation",
                "Random Automated Graph",
                "Recursive Algorithm Generator",
                "Retrained Artificial Grammar",
            ],
            "answer": "Retrieval-Augmented Generation",
            "explanation": "RAG retrieves relevant external information and supplies it to a generative model.",
            "difficulty": 0,
        },
        {
            "question": "What is the purpose of retrieval in a RAG pipeline?",
            "options": [
                "To find relevant information for the model's response",
                "To increase the model's number of layers",
                "To replace the user query",
                "To remove all external documents",
            ],
            "answer": "To find relevant information for the model's response",
            "explanation": "Retrieval supplies context that can ground the generated answer.",
            "difficulty": 1,
        },
        {
            "question": "Why is document chunking used in RAG?",
            "options": [
                "To divide large documents into manageable retrieval units",
                "To train the LLM from scratch",
                "To remove semantic meaning",
                "To convert all text into images",
            ],
            "answer": "To divide large documents into manageable retrieval units",
            "explanation": "Chunking helps retrieve relevant portions of long documents.",
            "difficulty": 2,
        },
        {
            "question": "A RAG system retrieves irrelevant passages despite a good embedding model. What is a useful next step?",
            "options": [
                "Evaluate chunking, metadata filters, and retrieval or reranking settings",
                "Remove the retrieval stage",
                "Increase the answer length only",
                "Ignore retrieval quality",
            ],
            "answer": "Evaluate chunking, metadata filters, and retrieval or reranking settings",
            "explanation": "Retrieval quality depends on more than embeddings, including chunk boundaries, filters, and ranking.",
            "difficulty": 3,
        },
    ],

    "LangChain": [
        {
            "question": "What is LangChain commonly used for?",
            "options": [
                "Building applications that connect LLMs with tools and data",
                "Designing computer processors",
                "Replacing Python",
                "Creating operating systems",
            ],
            "answer": "Building applications that connect LLMs with tools and data",
            "explanation": "LangChain provides components for building LLM-powered applications.",
            "difficulty": 0,
        },
        {
            "question": "What is a prompt template used for?",
            "options": [
                "Creating reusable prompts with variable inputs",
                "Storing model weights",
                "Compiling Python code",
                "Managing network hardware",
            ],
            "answer": "Creating reusable prompts with variable inputs",
            "explanation": "Prompt templates help construct prompts consistently using supplied values.",
            "difficulty": 1,
        },
        {
            "question": "What is the purpose of a retriever in a LangChain application?",
            "options": [
                "To fetch relevant documents for a query",
                "To train an LLM",
                "To render a web page",
                "To manage operating-system processes",
            ],
            "answer": "To fetch relevant documents for a query",
            "explanation": "A retriever searches a document collection and returns relevant documents.",
            "difficulty": 2,
        },
        {
            "question": "Why should an LLM application validate tool inputs and outputs?",
            "options": [
                "To improve reliability and prevent invalid tool operations",
                "To increase the model's context window",
                "To remove all external dependencies",
                "To guarantee every tool call succeeds",
            ],
            "answer": "To improve reliability and prevent invalid tool operations",
            "explanation": "Validation helps enforce expected schemas and handle failures safely.",
            "difficulty": 3,
        },
    ],

    "LLM APIs": [
        {
            "question": "What is an API key commonly used for when calling an LLM service?",
            "options": [
                "Authentication or identification of the API client",
                "Increasing the model's intelligence",
                "Changing the model architecture",
                "Creating training datasets",
            ],
            "answer": "Authentication or identification of the API client",
            "explanation": "API keys are commonly used to authenticate or identify clients.",
            "difficulty": 0,
        },
        {
            "question": "Why should API keys be stored outside publicly shared source code?",
            "options": [
                "To prevent unauthorized access and misuse",
                "To make Python execute faster",
                "To improve model accuracy",
                "To reduce prompt length",
            ],
            "answer": "To prevent unauthorized access and misuse",
            "explanation": "Secrets should be stored securely rather than committed to public repositories.",
            "difficulty": 1,
        },
        {
            "question": "What should an application do when an LLM API returns a rate-limit error?",
            "options": [
                "Use controlled retries with backoff and respect quota limits",
                "Retry continuously without delay",
                "Expose the API key in the UI",
                "Delete the user's profile",
            ],
            "answer": "Use controlled retries with backoff and respect quota limits",
            "explanation": "Backoff and quota-aware handling reduce repeated failures and unnecessary requests.",
            "difficulty": 2,
        },
        {
            "question": "Why is response validation important when consuming an LLM API?",
            "options": [
                "The response may be incomplete, malformed, or different from the expected schema",
                "Every API response is guaranteed to be valid JSON",
                "Validation increases the model's training data",
                "It removes the need for error handling",
            ],
            "answer": "The response may be incomplete, malformed, or different from the expected schema",
            "explanation": "Applications should validate model responses before using them in downstream logic.",
            "difficulty": 3,
        },
    ],

    "SQL": [
        {
            "question": "Which SQL command retrieves data from a table?",
            "options": ["SELECT", "INSERT", "UPDATE", "DELETE"],
            "answer": "SELECT",
            "explanation": "SELECT retrieves data from database tables.",
            "difficulty": 0,
        },
        {
            "question": "Which clause filters rows before grouping?",
            "options": ["WHERE", "ORDER BY", "HAVING", "LIMIT"],
            "answer": "WHERE",
            "explanation": "WHERE filters individual rows before grouping and aggregation.",
            "difficulty": 1,
        },
        {
            "question": "Which clause filters groups after aggregation?",
            "options": ["WHERE", "HAVING", "FROM", "DISTINCT"],
            "answer": "HAVING",
            "explanation": "HAVING applies conditions to groups formed by GROUP BY.",
            "difficulty": 2,
        },
        {
            "question": "What is the purpose of an index in a relational database?",
            "options": [
                "To speed up certain data retrieval operations",
                "To guarantee every query uses less storage",
                "To remove duplicate rows automatically",
                "To replace primary keys",
            ],
            "answer": "To speed up certain data retrieval operations",
            "explanation": "Indexes can improve lookup performance, though they also have storage and write costs.",
            "difficulty": 3,
        },
    ],

    "Git": [
        {
            "question": "Which Git command creates a local copy of a remote repository?",
            "options": ["git clone", "git push", "git commit", "git status"],
            "answer": "git clone",
            "explanation": "git clone copies a repository to your local machine.",
            "difficulty": 0,
        },
        {
            "question": "Which command records staged changes in Git history?",
            "options": ["git commit", "git pull", "git fetch", "git branch"],
            "answer": "git commit",
            "explanation": "git commit creates a new commit from staged changes.",
            "difficulty": 1,
        },
        {
            "question": "What is the purpose of a Git branch?",
            "options": [
                "To develop changes independently from another line of work",
                "To permanently delete repository history",
                "To upload files without commits",
                "To encrypt source code",
            ],
            "answer": "To develop changes independently from another line of work",
            "explanation": "Branches provide separate lines of development.",
            "difficulty": 2,
        },
        {
            "question": "What is a merge conflict?",
            "options": [
                "When Git cannot automatically reconcile competing changes",
                "When a repository has no branches",
                "When a commit message is too short",
                "When a file is ignored",
            ],
            "answer": "When Git cannot automatically reconcile competing changes",
            "explanation": "Conflicts require a developer to decide how overlapping changes should be combined.",
            "difficulty": 3,
        },
    ],

    "HTML/CSS": [
        {
            "question": "What does HTML primarily define?",
            "options": ["Webpage structure", "Database queries", "Server hardware", "Network routing"],
            "answer": "Webpage structure",
            "explanation": "HTML describes the structure and content of web pages.",
            "difficulty": 0,
        },
        {
            "question": "Which CSS property changes text colour?",
            "options": ["color", "font-style", "display", "position"],
            "answer": "color",
            "explanation": "The color property sets the foreground colour of text.",
            "difficulty": 1,
        },
        {
            "question": "What is the main purpose of CSS Flexbox?",
            "options": [
                "To arrange items in a flexible layout",
                "To execute SQL queries",
                "To define HTML metadata",
                "To manage server authentication",
            ],
            "answer": "To arrange items in a flexible layout",
            "explanation": "Flexbox provides a layout model for arranging items along a row or column.",
            "difficulty": 2,
        },
        {
            "question": "What is the purpose of a CSS media query?",
            "options": [
                "To apply styles based on device or viewport conditions",
                "To send requests to a database",
                "To compile JavaScript",
                "To create HTML forms automatically",
            ],
            "answer": "To apply styles based on device or viewport conditions",
            "explanation": "Media queries enable responsive styling based on conditions such as viewport width.",
            "difficulty": 3,
        },
    ],

    "JavaScript": [
        {
            "question": "Which keyword declares a block-scoped variable that can be reassigned?",
            "options": ["let", "const", "class", "import"],
            "answer": "let",
            "explanation": "let declares a block-scoped variable that can be reassigned.",
            "difficulty": 0,
        },
        {
            "question": "What does JSON.stringify() do?",
            "options": [
                "Converts a JavaScript value into a JSON string",
                "Parses JSON into an object",
                "Deletes an object",
                "Creates a database",
            ],
            "answer": "Converts a JavaScript value into a JSON string",
            "explanation": "JSON.stringify serializes a JavaScript value into a JSON-formatted string.",
            "difficulty": 1,
        },
        {
            "question": "What is a JavaScript Promise used for?",
            "options": [
                "Representing the eventual completion or failure of an asynchronous operation",
                "Defining a CSS layout",
                "Creating a database index",
                "Declaring a constant number",
            ],
            "answer": "Representing the eventual completion or failure of an asynchronous operation",
            "explanation": "Promises represent the result of an asynchronous operation.",
            "difficulty": 2,
        },
        {
            "question": "What is event delegation?",
            "options": [
                "Handling events on a parent element for its descendants",
                "Creating a new event for every database row",
                "Preventing all browser events",
                "Executing events only during page loading",
            ],
            "answer": "Handling events on a parent element for its descendants",
            "explanation": "Event delegation uses event bubbling to handle descendant events through a common ancestor.",
            "difficulty": 3,
        },
    ],

    "Linux": [
        {
            "question": "Which command lists files and directories in Linux?",
            "options": ["ls", "cd", "pwd", "mkdir"],
            "answer": "ls",
            "explanation": "ls displays directory contents.",
            "difficulty": 0,
        },
        {
            "question": "Which command displays the current working directory?",
            "options": ["pwd", "rm", "touch", "grep"],
            "answer": "pwd",
            "explanation": "pwd prints the current working directory.",
            "difficulty": 1,
        },
        {
            "question": "What does chmod modify?",
            "options": [
                "File or directory permissions",
                "File contents",
                "Network addresses",
                "System time",
            ],
            "answer": "File or directory permissions",
            "explanation": "chmod changes filesystem permission bits.",
            "difficulty": 2,
        },
        {
            "question": "What is the purpose of a Linux pipe?",
            "options": [
                "To pass one command's output as another command's input",
                "To encrypt a disk",
                "To create a new user",
                "To change file ownership",
            ],
            "answer": "To pass one command's output as another command's input",
            "explanation": "Pipes connect the standard output of one process to the standard input of another.",
            "difficulty": 3,
        },
    ],

    "Cloud Computing": [
        {
            "question": "What does cloud computing provide?",
            "options": [
                "Computing resources over a network on demand",
                "Only offline storage",
                "Only desktop applications",
                "A replacement for programming languages",
            ],
            "answer": "Computing resources over a network on demand",
            "explanation": "Cloud computing provides resources such as storage, compute, and services over a network.",
            "difficulty": 0,
        },
        {
            "question": "What is scalability in cloud computing?",
            "options": [
                "The ability to adjust resources as demand changes",
                "The ability to remove all users",
                "The ability to avoid backups",
                "The ability to run only one application",
            ],
            "answer": "The ability to adjust resources as demand changes",
            "explanation": "Scalability is the ability to increase or decrease resources to meet workload needs.",
            "difficulty": 1,
        },
        {
            "question": "What is the main idea behind serverless computing?",
            "options": [
                "The cloud provider manages much of the underlying server infrastructure",
                "Applications run without computers",
                "Developers must manage every physical server",
                "All code runs only in a browser",
            ],
            "answer": "The cloud provider manages much of the underlying server infrastructure",
            "explanation": "Serverless platforms abstract infrastructure management from developers.",
            "difficulty": 2,
        },
        {
            "question": "Why should cloud applications use least-privilege access?",
            "options": [
                "To give identities only the permissions needed for their tasks",
                "To allow every user administrator access",
                "To disable all authentication",
                "To make all resources publicly accessible",
            ],
            "answer": "To give identities only the permissions needed for their tasks",
            "explanation": "Least privilege limits the impact of accidental or malicious access.",
            "difficulty": 3,
        },
    ],

    "Networking": [
        {
            "question": "What does an IP address identify?",
            "options": [
                "A network interface or host address on an IP network",
                "A programming language",
                "A database table",
                "A file extension",
            ],
            "answer": "A network interface or host address on an IP network",
            "explanation": "IP addresses identify network interfaces for communication.",
            "difficulty": 0,
        },
        {
            "question": "Which protocol is commonly used for secure web communication?",
            "options": ["HTTPS", "FTP", "Telnet", "SMTP"],
            "answer": "HTTPS",
            "explanation": "HTTPS uses TLS to protect HTTP communication.",
            "difficulty": 1,
        },
        {
            "question": "What is the purpose of DNS?",
            "options": [
                "To translate domain names into network records such as IP addresses",
                "To encrypt every file",
                "To compile web applications",
                "To store machine learning models",
            ],
            "answer": "To translate domain names into network records such as IP addresses",
            "explanation": "DNS resolves domain names into records used by network clients.",
            "difficulty": 2,
        },
        {
            "question": "What is the main purpose of TCP's retransmission mechanism?",
            "options": [
                "To recover from lost data segments",
                "To assign domain names",
                "To compress images",
                "To select a database schema",
            ],
            "answer": "To recover from lost data segments",
            "explanation": "TCP retransmits data when acknowledgements indicate that segments may have been lost.",
            "difficulty": 3,
        },
    ],

    "Cybersecurity": [
        {
            "question": "What is phishing?",
            "options": [
                "A deceptive attempt to obtain sensitive information",
                "A method of compressing files",
                "A database indexing method",
                "A programming language",
            ],
            "answer": "A deceptive attempt to obtain sensitive information",
            "explanation": "Phishing uses deceptive messages or sites to trick people into revealing information.",
            "difficulty": 0,
        },
        {
            "question": "What does multi-factor authentication require?",
            "options": [
                "More than one type of authentication factor",
                "Only a username",
                "Only a longer password",
                "No identity verification",
            ],
            "answer": "More than one type of authentication factor",
            "explanation": "MFA combines different authentication factors, such as knowledge and possession.",
            "difficulty": 1,
        },
        {
            "question": "What is the principle of least privilege?",
            "options": [
                "Granting only the minimum access necessary",
                "Giving everyone administrator access",
                "Disabling all access controls",
                "Sharing passwords among users",
            ],
            "answer": "Granting only the minimum access necessary",
            "explanation": "Least privilege limits access to what is required for a task.",
            "difficulty": 2,
        },
        {
            "question": "What is the purpose of a cryptographic hash in integrity checking?",
            "options": [
                "To produce a digest that can help detect data changes",
                "To decrypt data without a key",
                "To guarantee a file is harmless",
                "To compress a database",
            ],
            "answer": "To produce a digest that can help detect data changes",
            "explanation": "A cryptographic hash can help detect changes when compared against a trusted digest.",
            "difficulty": 3,
        },
    ],

    "UI/UX Design": [
        {
            "question": "What is the main goal of user experience design?",
            "options": [
                "To make products useful and usable for people",
                "To increase code complexity",
                "To remove user feedback",
                "To focus only on colours",
            ],
            "answer": "To make products useful and usable for people",
            "explanation": "UX design considers the overall experience of using a product.",
            "difficulty": 0,
        },
        {
            "question": "What is a wireframe?",
            "options": [
                "A simplified representation of a screen's layout",
                "A finished backend API",
                "A database backup",
                "A compiled application",
            ],
            "answer": "A simplified representation of a screen's layout",
            "explanation": "Wireframes communicate structure and layout before detailed visual design.",
            "difficulty": 1,
        },
        {
            "question": "Why are usability tests conducted?",
            "options": [
                "To observe users interacting with a design and identify problems",
                "To measure server CPU temperature",
                "To replace all design decisions with guesses",
                "To test database encryption",
            ],
            "answer": "To observe users interacting with a design and identify problems",
            "explanation": "Usability testing reveals how real users understand and use an interface.",
            "difficulty": 2,
        },
        {
            "question": "What is the value of testing a prototype before full development?",
            "options": [
                "It can reveal usability issues early and reduce costly rework",
                "It guarantees the final product has no defects",
                "It removes the need for user research",
                "It automatically writes production code",
            ],
            "answer": "It can reveal usability issues early and reduce costly rework",
            "explanation": "Prototypes allow teams to test assumptions before investing in full implementation.",
            "difficulty": 3,
        },
    ],

    "Figma": [
        {
            "question": "What is Figma primarily used for?",
            "options": [
                "Interface design and prototyping",
                "Database administration",
                "Operating system development",
                "Network packet analysis",
            ],
            "answer": "Interface design and prototyping",
            "explanation": "Figma is a collaborative interface design and prototyping tool.",
            "difficulty": 0,
        },
        {
            "question": "What is a component in Figma?",
            "options": [
                "A reusable design element",
                "A database connection",
                "A programming language",
                "A network protocol",
            ],
            "answer": "A reusable design element",
            "explanation": "Components can be reused across designs through instances.",
            "difficulty": 1,
        },
        {
            "question": "What is the purpose of Auto Layout?",
            "options": [
                "To arrange and resize elements based on content and spacing rules",
                "To export a database",
                "To create server endpoints",
                "To convert designs into machine learning models",
            ],
            "answer": "To arrange and resize elements based on content and spacing rules",
            "explanation": "Auto Layout helps create flexible designs that adapt to content changes.",
            "difficulty": 2,
        },
        {
            "question": "Why are component variants useful?",
            "options": [
                "They organize related component states or styles",
                "They automatically create backend APIs",
                "They replace all frames",
                "They prevent collaborative editing",
            ],
            "answer": "They organize related component states or styles",
            "explanation": "Variants group related component options, such as button states and sizes.",
            "difficulty": 3,
        },
    ],

    "Excel": [
        {
            "question": "Which Excel function adds values?",
            "options": ["SUM", "COUNT", "LEFT", "ROUND"],
            "answer": "SUM",
            "explanation": "SUM adds numbers in a range or list.",
            "difficulty": 0,
        },
        {
            "question": "What does COUNT count?",
            "options": [
                "Cells containing numbers",
                "Only blank cells",
                "Only text characters",
                "The number of worksheets",
            ],
            "answer": "Cells containing numbers",
            "explanation": "COUNT counts cells containing numeric values.",
            "difficulty": 1,
        },
        {
            "question": "What is a pivot table useful for?",
            "options": [
                "Summarizing and analyzing data by categories",
                "Writing application code",
                "Encrypting files",
                "Creating network connections",
            ],
            "answer": "Summarizing and analyzing data by categories",
            "explanation": "Pivot tables summarize and reorganize data for analysis.",
            "difficulty": 2,
        },
        {
            "question": "Why use absolute cell references in a formula?",
            "options": [
                "To keep a referenced cell fixed when copying the formula",
                "To delete the referenced cell",
                "To convert text into a chart",
                "To automatically sort a worksheet",
            ],
            "answer": "To keep a referenced cell fixed when copying the formula",
            "explanation": "Absolute references, such as $A$1, do not change when copied.",
            "difficulty": 3,
        },
    ],

    "Data Visualization": [
        {
            "question": "Which chart is commonly used to show trends over time?",
            "options": ["Line chart", "Pie chart", "Treemap", "Word cloud"],
            "answer": "Line chart",
            "explanation": "Line charts show how values change across an ordered sequence such as time.",
            "difficulty": 0,
        },
        {
            "question": "Which chart is useful for comparing categories?",
            "options": ["Bar chart", "Scatter plot only", "Map only", "Network graph only"],
            "answer": "Bar chart",
            "explanation": "Bar charts compare values across categories.",
            "difficulty": 1,
        },
        {
            "question": "When is a scatter plot especially useful?",
            "options": [
                "When exploring relationships between two numerical variables",
                "When showing a single total only",
                "When displaying a document's text",
                "When listing category names alphabetically",
            ],
            "answer": "When exploring relationships between two numerical variables",
            "explanation": "Scatter plots help reveal associations, clusters, and outliers between numerical variables.",
            "difficulty": 2,
        },
        {
            "question": "What is a common risk of using a truncated y-axis in a bar chart?",
            "options": [
                "It can exaggerate apparent differences between categories",
                "It always removes missing values",
                "It makes every category equal",
                "It prevents labels from displaying",
            ],
            "answer": "It can exaggerate apparent differences between categories",
            "explanation": "A truncated axis can visually overstate differences, especially in bar charts.",
            "difficulty": 3,
        },
    ],
}


# Written assessment variants.
# Each skill gets three distinct question styles.
# The assessment engine selects a variant according to the level.

SKILL_NAMES = list(MCQ_BANK.keys())

SHORT_VARIANTS = {
    skill: [
        f"Explain the fundamental concepts of {skill} and describe one practical use case.",
        f"Suppose you are using {skill} in a student project. Explain how you would apply it and what challenges you might face.",
        f"Describe a technical problem involving {skill}. Explain how you would investigate and solve it.",
    ]
    for skill in SKILL_NAMES
}

INTERVIEW_VARIANTS = {
    skill: [
        f"Explain {skill} as if you were discussing it in a technical interview. Include a practical example.",
        f"Describe a project or real-world situation where you would use {skill}. Defend your technical choices.",
        f"An interviewer gives you a problem involving {skill}. Explain your approach, trade-offs, and how you would validate your solution.",
    ]
    for skill in SKILL_NAMES
}
