"""
Course Catalog
Maps each ESCO skill to 2-3 recommended courses with platform info.
Users can search for these course titles on the respective platforms.
"""

# skill (lowercase) -> list of {title, platform, level}
COURSE_CATALOG: dict[str, list[dict]] = {
    "python": [
        {"title": "Python for Everybody Specialization", "platform": "Coursera (University of Michigan)", "level": "Beginner"},
        {"title": "Complete Python Bootcamp: From Zero to Hero", "platform": "Udemy", "level": "Beginner"},
        {"title": "Introduction to Python Programming", "platform": "edX (Georgia Tech)", "level": "Beginner"},
    ],
    "machine learning": [
        {"title": "Machine Learning Specialization", "platform": "Coursera (Andrew Ng / DeepLearning.AI)", "level": "Intermediate"},
        {"title": "Machine Learning A-Z", "platform": "Udemy", "level": "Intermediate"},
        {"title": "Machine Learning with Python", "platform": "Coursera (IBM)", "level": "Beginner"},
    ],
    "deep learning": [
        {"title": "Deep Learning Specialization", "platform": "Coursera (DeepLearning.AI)", "level": "Intermediate"},
        {"title": "Practical Deep Learning for Coders", "platform": "fast.ai (Free)", "level": "Intermediate"},
        {"title": "Deep Learning with PyTorch", "platform": "Udemy", "level": "Intermediate"},
    ],
    "statistics": [
        {"title": "Statistics with Python Specialization", "platform": "Coursera (University of Michigan)", "level": "Beginner"},
        {"title": "Statistics and Probability", "platform": "Khan Academy (Free)", "level": "Beginner"},
        {"title": "Intro to Statistics", "platform": "Udacity (Free)", "level": "Beginner"},
    ],
    "data visualization": [
        {"title": "Data Visualization with Python", "platform": "Coursera (IBM)", "level": "Beginner"},
        {"title": "Matplotlib & Seaborn: Python Data Visualization", "platform": "Udemy", "level": "Beginner"},
        {"title": "Data Visualization", "platform": "Kaggle (Free)", "level": "Beginner"},
    ],
    "sql": [
        {"title": "SQL for Data Science", "platform": "Coursera (UC Davis)", "level": "Beginner"},
        {"title": "The Complete SQL Bootcamp", "platform": "Udemy", "level": "Beginner"},
        {"title": "Intro to SQL", "platform": "Kaggle (Free)", "level": "Beginner"},
    ],
    "tensorflow": [
        {"title": "TensorFlow Developer Professional Certificate", "platform": "Coursera (DeepLearning.AI)", "level": "Intermediate"},
        {"title": "TensorFlow 2.0 Complete Course", "platform": "Udemy", "level": "Intermediate"},
        {"title": "Intro to TensorFlow for Deep Learning", "platform": "Udacity (Free)", "level": "Intermediate"},
    ],
    "pytorch": [
        {"title": "PyTorch for Deep Learning Bootcamp", "platform": "Udemy", "level": "Intermediate"},
        {"title": "Deep Learning with PyTorch: A 60 Minute Blitz", "platform": "PyTorch Official Docs (Free)", "level": "Intermediate"},
        {"title": "Practical Deep Learning for Coders", "platform": "fast.ai (Free)", "level": "Intermediate"},
    ],
    "pandas": [
        {"title": "Pandas", "platform": "Kaggle (Free)", "level": "Beginner"},
        {"title": "Data Analysis with Python", "platform": "Coursera (IBM)", "level": "Beginner"},
        {"title": "Data Manipulation with pandas", "platform": "DataCamp", "level": "Beginner"},
    ],
    "scikit-learn": [
        {"title": "Supervised Machine Learning: Regression and Classification", "platform": "Coursera (DeepLearning.AI)", "level": "Intermediate"},
        {"title": "Machine Learning with scikit-learn", "platform": "DataCamp", "level": "Intermediate"},
        {"title": "Intro to Machine Learning", "platform": "Kaggle (Free)", "level": "Beginner"},
    ],
    "r": [
        {"title": "R Programming", "platform": "Coursera (Johns Hopkins)", "level": "Beginner"},
        {"title": "Data Science: R Basics", "platform": "edX (Harvard)", "level": "Beginner"},
        {"title": "Introduction to R", "platform": "DataCamp (Free first chapter)", "level": "Beginner"},
    ],
    "jupyter": [
        {"title": "Jupyter Notebook for Data Science", "platform": "Udemy", "level": "Beginner"},
        {"title": "Python Data Science Handbook (uses Jupyter)", "platform": "GitHub (Free)", "level": "Beginner"},
    ],
    "feature engineering": [
        {"title": "Feature Engineering", "platform": "Kaggle (Free)", "level": "Intermediate"},
        {"title": "Feature Engineering for Machine Learning", "platform": "Udemy", "level": "Intermediate"},
    ],
    "model evaluation": [
        {"title": "Evaluating Machine Learning Models", "platform": "O'Reilly (Free preview)", "level": "Intermediate"},
        {"title": "Advanced Learning Algorithms", "platform": "Coursera (DeepLearning.AI)", "level": "Intermediate"},
    ],
    "spark": [
        {"title": "Apache Spark and Delta Lake Under the Hood", "platform": "Databricks Academy (Free)", "level": "Intermediate"},
        {"title": "Taming Big Data with Apache Spark and Python", "platform": "Udemy", "level": "Intermediate"},
    ],
    "hadoop": [
        {"title": "Big Data Hadoop and Spark Developer", "platform": "Udemy", "level": "Intermediate"},
        {"title": "Big Data Essentials: HDFS, MapReduce and Spark", "platform": "Coursera (Yandex)", "level": "Intermediate"},
    ],
    "tableau": [
        {"title": "Tableau 2024 A-Z: Hands-On Tableau Training", "platform": "Udemy", "level": "Beginner"},
        {"title": "Data Visualization with Tableau Specialization", "platform": "Coursera (UC Davis)", "level": "Beginner"},
        {"title": "Tableau Public (Free tool + tutorials)", "platform": "Tableau Official (Free)", "level": "Beginner"},
    ],
    "mlops": [
        {"title": "Machine Learning Engineering for Production (MLOps)", "platform": "Coursera (DeepLearning.AI)", "level": "Advanced"},
        {"title": "MLOps Fundamentals", "platform": "Coursera (Google Cloud)", "level": "Advanced"},
    ],
    "model deployment": [
        {"title": "Deploying Machine Learning Models in Production", "platform": "Coursera (DeepLearning.AI)", "level": "Advanced"},
        {"title": "FastAPI - The Complete Course", "platform": "Udemy", "level": "Intermediate"},
    ],
    "docker": [
        {"title": "Docker and Kubernetes: The Complete Guide", "platform": "Udemy", "level": "Intermediate"},
        {"title": "Docker for Beginners", "platform": "Docker Official Docs (Free)", "level": "Beginner"},
        {"title": "Containerization with Docker", "platform": "Coursera (Duke University)", "level": "Beginner"},
    ],
    "kubernetes": [
        {"title": "Kubernetes for the Absolute Beginners", "platform": "Udemy", "level": "Intermediate"},
        {"title": "Introduction to Kubernetes", "platform": "edX (Linux Foundation, Free audit)", "level": "Intermediate"},
    ],
    "rest api": [
        {"title": "REST APIs with Flask and Python", "platform": "Udemy", "level": "Intermediate"},
        {"title": "APIs and Web Services", "platform": "Coursera (IBM)", "level": "Beginner"},
    ],
    "microservices": [
        {"title": "Microservices with Node JS and React", "platform": "Udemy", "level": "Advanced"},
        {"title": "Architecting with Google Kubernetes Engine", "platform": "Coursera (Google Cloud)", "level": "Advanced"},
    ],
    "git": [
        {"title": "Git and GitHub for Beginners - Crash Course", "platform": "YouTube - freeCodeCamp (Free)", "level": "Beginner"},
        {"title": "Version Control with Git", "platform": "Udacity (Free)", "level": "Beginner"},
    ],
    "postgresql": [
        {"title": "The Complete SQL and Databases Bootcamp", "platform": "Udemy", "level": "Beginner"},
        {"title": "PostgreSQL for Everybody", "platform": "Coursera (University of Michigan)", "level": "Beginner"},
    ],
    "redis": [
        {"title": "Redis Bootcamp for Beginners", "platform": "Udemy", "level": "Intermediate"},
    ],
    "node.js": [
        {"title": "The Complete Node.js Developer Course", "platform": "Udemy", "level": "Intermediate"},
        {"title": "Server-side Development with NodeJS", "platform": "Coursera (Hong Kong UST)", "level": "Intermediate"},
    ],
    "django": [
        {"title": "Python and Django Full Stack Web Developer Bootcamp", "platform": "Udemy", "level": "Intermediate"},
        {"title": "Django for Everybody Specialization", "platform": "Coursera (University of Michigan)", "level": "Intermediate"},
    ],
    "flask": [
        {"title": "REST APIs with Flask and Python", "platform": "Udemy", "level": "Intermediate"},
        {"title": "Flask Web Development", "platform": "O'Reilly / Miguel Grinberg (Free tutorial)", "level": "Intermediate"},
    ],
    "aws": [
        {"title": "AWS Certified Cloud Practitioner", "platform": "AWS Training (Free)", "level": "Beginner"},
        {"title": "Ultimate AWS Certified Solutions Architect", "platform": "Udemy", "level": "Intermediate"},
        {"title": "AWS Fundamentals Specialization", "platform": "Coursera (AWS)", "level": "Beginner"},
    ],
    "system design": [
        {"title": "Grokking the System Design Interview", "platform": "Educative.io", "level": "Advanced"},
        {"title": "System Design for Developers", "platform": "Udemy", "level": "Advanced"},
    ],
    "ci/cd": [
        {"title": "CI/CD Pipelines with Jenkins", "platform": "Udemy", "level": "Intermediate"},
        {"title": "DevOps on AWS Specialization", "platform": "Coursera (AWS)", "level": "Intermediate"},
    ],
    "javascript": [
        {"title": "The Complete JavaScript Course 2024", "platform": "Udemy", "level": "Beginner"},
        {"title": "JavaScript Algorithms and Data Structures", "platform": "freeCodeCamp (Free)", "level": "Beginner"},
        {"title": "JavaScript: Understanding the Weird Parts", "platform": "Udemy", "level": "Intermediate"},
    ],
    "react": [
        {"title": "React - The Complete Guide", "platform": "Udemy", "level": "Intermediate"},
        {"title": "Front End Development Libraries", "platform": "freeCodeCamp (Free)", "level": "Intermediate"},
        {"title": "Full-Stack Web Development with React Specialization", "platform": "Coursera (Hong Kong UST)", "level": "Intermediate"},
    ],
    "typescript": [
        {"title": "Understanding TypeScript", "platform": "Udemy", "level": "Intermediate"},
        {"title": "TypeScript Fundamentals", "platform": "Pluralsight", "level": "Intermediate"},
    ],
    "html": [
        {"title": "Responsive Web Design", "platform": "freeCodeCamp (Free)", "level": "Beginner"},
        {"title": "HTML and CSS In-Depth", "platform": "Coursera (Meta)", "level": "Beginner"},
    ],
    "css": [
        {"title": "CSS - The Complete Guide 2024", "platform": "Udemy", "level": "Beginner"},
        {"title": "Responsive Web Design", "platform": "freeCodeCamp (Free)", "level": "Beginner"},
    ],
    "redux": [
        {"title": "Modern React with Redux", "platform": "Udemy", "level": "Intermediate"},
    ],
    "vue.js": [
        {"title": "Vue - The Complete Guide", "platform": "Udemy", "level": "Intermediate"},
    ],
    "terraform": [
        {"title": "HashiCorp Certified: Terraform Associate", "platform": "Udemy", "level": "Intermediate"},
        {"title": "Terraform on Azure", "platform": "Coursera (Microsoft)", "level": "Intermediate"},
    ],
    "ansible": [
        {"title": "Ansible for the Absolute Beginner", "platform": "Udemy", "level": "Beginner"},
    ],
    "linux": [
        {"title": "Introduction to Linux", "platform": "edX (Linux Foundation, Free audit)", "level": "Beginner"},
        {"title": "The Linux Command Line Bootcamp", "platform": "Udemy", "level": "Beginner"},
    ],
    "azure": [
        {"title": "Microsoft Azure Fundamentals AZ-900", "platform": "Microsoft Learn (Free)", "level": "Beginner"},
        {"title": "AZ-900: Microsoft Azure Fundamentals Exam Prep", "platform": "Udemy", "level": "Beginner"},
    ],
    "gcp": [
        {"title": "Google Cloud Fundamentals: Core Infrastructure", "platform": "Coursera (Google Cloud)", "level": "Beginner"},
        {"title": "Google Cloud Digital Leader Training", "platform": "Coursera (Google Cloud)", "level": "Beginner"},
    ],
    "nlp": [
        {"title": "Natural Language Processing Specialization", "platform": "Coursera (DeepLearning.AI)", "level": "Intermediate"},
        {"title": "NLP with Python for Machine Learning", "platform": "Udemy", "level": "Intermediate"},
        {"title": "Natural Language Processing", "platform": "Kaggle (Free)", "level": "Beginner"},
    ],
    "bert": [
        {"title": "NLP with Transformers (BERT, GPT)", "platform": "Udemy", "level": "Advanced"},
        {"title": "Hugging Face NLP Course", "platform": "Hugging Face (Free)", "level": "Intermediate"},
    ],
    "transformers": [
        {"title": "Hugging Face NLP Course", "platform": "Hugging Face (Free)", "level": "Intermediate"},
        {"title": "Attention is All You Need (Transformer paper walkthrough)", "platform": "YouTube - Andrej Karpathy (Free)", "level": "Advanced"},
    ],
    "text classification": [
        {"title": "Natural Language Processing Specialization", "platform": "Coursera (DeepLearning.AI)", "level": "Intermediate"},
        {"title": "Hugging Face NLP Course", "platform": "Hugging Face (Free)", "level": "Intermediate"},
    ],
    "named entity recognition": [
        {"title": "Natural Language Processing Specialization", "platform": "Coursera (DeepLearning.AI)", "level": "Intermediate"},
        {"title": "Advanced NLP with spaCy", "platform": "spaCy Official Course (Free)", "level": "Intermediate"},
    ],
    "information extraction": [
        {"title": "Natural Language Processing Specialization", "platform": "Coursera (DeepLearning.AI)", "level": "Intermediate"},
    ],
    "hugging face": [
        {"title": "Hugging Face NLP Course", "platform": "Hugging Face (Free)", "level": "Intermediate"},
        {"title": "NLP with Transformers using Hugging Face", "platform": "Udemy", "level": "Intermediate"},
    ],
    "spacy": [
        {"title": "Advanced NLP with spaCy", "platform": "spaCy Official Course (Free)", "level": "Intermediate"},
    ],
    "nltk": [
        {"title": "Natural Language Processing with NLTK", "platform": "Udemy", "level": "Beginner"},
    ],
    "research": [
        {"title": "How to Write and Publish a Scientific Paper", "platform": "Coursera (Ecole Polytechnique)", "level": "Beginner"},
    ],
    "statistical analysis": [
        {"title": "Statistics with Python Specialization", "platform": "Coursera (University of Michigan)", "level": "Beginner"},
    ],
    "power bi": [
        {"title": "Microsoft Power BI Desktop for Business Intelligence", "platform": "Udemy", "level": "Beginner"},
        {"title": "Analyzing and Visualizing Data with Power BI", "platform": "edX (Microsoft)", "level": "Beginner"},
    ],
    "excel": [
        {"title": "Microsoft Excel - Excel from Beginner to Advanced", "platform": "Udemy", "level": "Beginner"},
        {"title": "Excel Skills for Business Specialization", "platform": "Coursera (Macquarie University)", "level": "Beginner"},
    ],
    "etl": [
        {"title": "ETL and Data Pipelines with Shell, Airflow and Kafka", "platform": "Coursera (IBM)", "level": "Intermediate"},
    ],
    "business intelligence": [
        {"title": "Business Intelligence and Data Warehousing", "platform": "Coursera", "level": "Intermediate"},
        {"title": "Microsoft Power BI Desktop for Business Intelligence", "platform": "Udemy", "level": "Beginner"},
    ],
    "a/b testing": [
        {"title": "A/B Testing by Google", "platform": "Udacity (Free)", "level": "Intermediate"},
    ],
    "cloud computing": [
        {"title": "Cloud Computing Specialization", "platform": "Coursera (Illinois)", "level": "Intermediate"},
        {"title": "AWS Certified Cloud Practitioner", "platform": "AWS Training (Free)", "level": "Beginner"},
    ],
    "graphql": [
        {"title": "GraphQL with React: The Complete Developers Guide", "platform": "Udemy", "level": "Intermediate"},
    ],
    "authentication": [
        {"title": "Web Security and the OWASP Top 10", "platform": "Pluralsight", "level": "Intermediate"},
    ],
    "unit testing": [
        {"title": "Python Testing with pytest", "platform": "Udemy", "level": "Intermediate"},
    ],
    "responsive design": [
        {"title": "Responsive Web Design", "platform": "freeCodeCamp (Free)", "level": "Beginner"},
    ],
    "figma": [
        {"title": "Figma UI UX Design Essentials", "platform": "Udemy", "level": "Beginner"},
    ],
    "webpack": [
        {"title": "Webpack 5: The Complete Guide For Beginners", "platform": "Udemy", "level": "Intermediate"},
    ],
    "bash scripting": [
        {"title": "Linux Shell Scripting: A Project-Based Approach", "platform": "Udemy", "level": "Beginner"},
    ],
    "networking": [
        {"title": "The Bits and Bytes of Computer Networking", "platform": "Coursera (Google)", "level": "Beginner"},
    ],
    "security": [
        {"title": "Google Cybersecurity Certificate", "platform": "Coursera (Google)", "level": "Beginner"},
        {"title": "CompTIA Security+ Prep", "platform": "Udemy", "level": "Intermediate"},
    ],
    "prometheus": [
        {"title": "Prometheus and Grafana: Complete Hands-On", "platform": "Udemy", "level": "Intermediate"},
    ],
    "grafana": [
        {"title": "Prometheus and Grafana: Complete Hands-On", "platform": "Udemy", "level": "Intermediate"},
    ],
    "monitoring": [
        {"title": "DevOps Monitoring Deep Dive", "platform": "Linux Foundation (Free audit)", "level": "Intermediate"},
    ],
    "jenkins": [
        {"title": "DevOps: CI/CD with Jenkins pipelines", "platform": "Udemy", "level": "Intermediate"},
    ],
    "onnx": [
        {"title": "Machine Learning Engineering for Production (MLOps)", "platform": "Coursera (DeepLearning.AI)", "level": "Advanced"},
    ],
    "model optimization": [
        {"title": "Machine Learning Engineering for Production (MLOps)", "platform": "Coursera (DeepLearning.AI)", "level": "Advanced"},
    ],
    "academic writing": [
        {"title": "Writing in the Sciences", "platform": "Coursera (Stanford)", "level": "Beginner"},
    ],
    "machine translation": [
        {"title": "Natural Language Processing Specialization", "platform": "Coursera (DeepLearning.AI)", "level": "Advanced"},
    ],
    "data cleaning": [
        {"title": "Data Cleaning", "platform": "Kaggle (Free)", "level": "Beginner"},
    ],
    "reporting": [
        {"title": "Data Visualization with Tableau Specialization", "platform": "Coursera (UC Davis)", "level": "Beginner"},
    ],
    "google analytics": [
        {"title": "Google Analytics Certification", "platform": "Google Skillshop (Free)", "level": "Beginner"},
    ],
    "dashboard design": [
        {"title": "Data Visualization with Tableau", "platform": "Coursera (UC Davis)", "level": "Beginner"},
    ],
    "java": [
        {"title": "Java Programming and Software Engineering Fundamentals", "platform": "Coursera (Duke University)", "level": "Beginner"},
        {"title": "The Complete Java Masterclass", "platform": "Udemy", "level": "Beginner"},
    ],
    "angular": [
        {"title": "Angular - The Complete Guide", "platform": "Udemy", "level": "Intermediate"},
    ],

    # ── Science & Research ─────────────────────────────────────────────────
    "scientific writing": [
        {"title": "Writing in the Sciences", "platform": "Coursera (Stanford)", "level": "Beginner"},
        {"title": "Academic English: Writing Specialization", "platform": "Coursera (UC Irvine)", "level": "Beginner"},
    ],
    "literature review": [
        {"title": "How to Write a Literature Review", "platform": "YouTube - Academic English Now (Free)", "level": "Beginner"},
        {"title": "Research Methods for the Social Sciences", "platform": "Coursera", "level": "Beginner"},
    ],
    "research methodology": [
        {"title": "Understanding Research Methods", "platform": "Coursera (University of London)", "level": "Beginner"},
        {"title": "Qualitative Research Methods", "platform": "Coursera (University of Amsterdam)", "level": "Beginner"},
    ],
    "experimental design": [
        {"title": "Design of Experiments", "platform": "Coursera (Arizona State University)", "level": "Intermediate"},
        {"title": "Statistics for Research Projects", "platform": "edX (University of Edinburgh)", "level": "Intermediate"},
    ],
    "grant writing": [
        {"title": "Grant Writing: Proposal Development Strategies", "platform": "Coursera (University of California)", "level": "Intermediate"},
    ],
    "peer review": [
        {"title": "Peer Review: The Art of Scientific Critique", "platform": "Coursera (Epita)", "level": "Intermediate"},
    ],
    "lab techniques": [
        {"title": "Everyday Excel Specialist", "platform": "Coursera (University of Colorado)", "level": "Beginner"},
        {"title": "Laboratory Fundamentals of Biological Engineering", "platform": "edX (MIT OpenCourseWare)", "level": "Intermediate"},
    ],
    "data interpretation": [
        {"title": "Data Analysis and Visualization Foundations", "platform": "Coursera (IBM)", "level": "Beginner"},
    ],
    "spss": [
        {"title": "IBM SPSS Statistics", "platform": "Coursera (IBM)", "level": "Beginner"},
        {"title": "SPSS for Research", "platform": "Udemy", "level": "Beginner"},
    ],
    "gis": [
        {"title": "GIS, Mapping, and Spatial Analysis Specialization", "platform": "Coursera (University of Toronto)", "level": "Beginner"},
        {"title": "Esri ArcGIS Training", "platform": "Esri Training (Free intro)", "level": "Beginner"},
    ],
    "arcgis": [
        {"title": "GIS Specialization", "platform": "Coursera (UC Davis)", "level": "Beginner"},
        {"title": "ArcGIS Basics", "platform": "Esri Training (Free)", "level": "Beginner"},
    ],
    "environmental assessment": [
        {"title": "Environmental Management and Ethics", "platform": "Coursera (Duke University)", "level": "Beginner"},
        {"title": "Environmental Impact Assessment", "platform": "edX (TU Delft)", "level": "Intermediate"},
    ],
    "field sampling": [
        {"title": "Ecology: Ecosystem Dynamics and Conservation", "platform": "Coursera (AMNH)", "level": "Beginner"},
    ],
    "remote sensing": [
        {"title": "Remote Sensing with Google Earth Engine", "platform": "Coursera", "level": "Intermediate"},
        {"title": "Introduction to Remote Sensing", "platform": "edX (University of Alberta)", "level": "Beginner"},
    ],
    "ecology": [
        {"title": "Introduction to Biology", "platform": "edX (MIT OpenCourseWare, Free)", "level": "Beginner"},
        {"title": "Ecology and Wildlife Conservation", "platform": "Coursera (University of Leeds)", "level": "Beginner"},
    ],
    "environmental impact assessment": [
        {"title": "Environmental Impact Assessment", "platform": "edX (TU Delft)", "level": "Intermediate"},
    ],
    "regulatory compliance": [
        {"title": "Regulatory Compliance Fundamentals", "platform": "Coursera", "level": "Intermediate"},
    ],
    "pcr": [
        {"title": "Molecular Biology - Part 1: DNA Replication and Repair", "platform": "edX (MIT)", "level": "Intermediate"},
    ],
    "cell culture": [
        {"title": "Bioinformatics Specialization", "platform": "Coursera (UC San Diego)", "level": "Intermediate"},
    ],
    "microscopy": [
        {"title": "Cellular Mechanisms of Brain Function", "platform": "edX (EPFL)", "level": "Advanced"},
    ],
    "elisa": [
        {"title": "Immunology", "platform": "Coursera (Duke University)", "level": "Intermediate"},
    ],
    "lab safety": [
        {"title": "Laboratory Safety", "platform": "OSHA Training (Free)", "level": "Beginner"},
    ],
    "medical terminology": [
        {"title": "Medical Terminology", "platform": "Coursera (University of Pittsburgh)", "level": "Beginner"},
    ],
    "immunoassay": [
        {"title": "Immunology", "platform": "Coursera (Duke University)", "level": "Intermediate"},
    ],
    "clinical trials": [
        {"title": "Clinical Trials Design", "platform": "Coursera (Johns Hopkins)", "level": "Intermediate"},
        {"title": "Good Clinical Practice (GCP) Certification", "platform": "CITI Program", "level": "Beginner"},
    ],
    "biochemistry": [
        {"title": "Biochemistry: Biomolecules, Methods, and Mechanisms", "platform": "edX (MIT)", "level": "Intermediate"},
    ],
    "matlab": [
        {"title": "Introduction to Programming with MATLAB", "platform": "Coursera (Vanderbilt University)", "level": "Beginner"},
        {"title": "MATLAB Onramp", "platform": "MathWorks (Free)", "level": "Beginner"},
    ],
    "latex": [
        {"title": "LaTeX for Students, Engineers, and Scientists", "platform": "Udemy", "level": "Beginner"},
        {"title": "LaTeX Tutorials", "platform": "Overleaf Documentation (Free)", "level": "Beginner"},
    ],
    "simulation": [
        {"title": "Computational Physics with Python", "platform": "Udemy", "level": "Intermediate"},
    ],
    "optics": [
        {"title": "Fundamentals of Waves and Vibrations", "platform": "edX (Ecole Polytechnique)", "level": "Intermediate"},
    ],
    "quantum mechanics": [
        {"title": "Quantum Mechanics for Scientists and Engineers", "platform": "edX (Stanford)", "level": "Advanced"},
    ],
    "hplc": [
        {"title": "Analytical Chemistry", "platform": "MIT OpenCourseWare (Free)", "level": "Intermediate"},
    ],
    "spectroscopy": [
        {"title": "Introduction to Solid State Chemistry", "platform": "edX (MIT, Free audit)", "level": "Intermediate"},
    ],
    "titration": [
        {"title": "Chemistry: Concept Development and Application", "platform": "Coursera (Rice University)", "level": "Beginner"},
    ],
    "quality control": [
        {"title": "Six Sigma and the Organization", "platform": "Coursera (University System of Georgia)", "level": "Intermediate"},
    ],
    "gc-ms": [
        {"title": "Analytical Chemistry", "platform": "MIT OpenCourseWare (Free)", "level": "Intermediate"},
    ],
    "organic chemistry": [
        {"title": "Organic Chemistry I", "platform": "edX (MIT, Free audit)", "level": "Intermediate"},
    ],

    # ── Arts & Design ──────────────────────────────────────────────────────
    "adobe photoshop": [
        {"title": "Adobe Photoshop CC – Essentials Training Course", "platform": "Udemy", "level": "Beginner"},
        {"title": "Photoshop Essential Training", "platform": "LinkedIn Learning", "level": "Beginner"},
        {"title": "Photoshop Tutorials", "platform": "Adobe Free Tutorials (Free)", "level": "Beginner"},
    ],
    "adobe illustrator": [
        {"title": "Adobe Illustrator CC – Essentials Training", "platform": "Udemy", "level": "Beginner"},
        {"title": "Illustrator Essential Training", "platform": "LinkedIn Learning", "level": "Beginner"},
    ],
    "indesign": [
        {"title": "InDesign Essential Training", "platform": "LinkedIn Learning", "level": "Beginner"},
        {"title": "Adobe InDesign for Beginners", "platform": "Udemy", "level": "Beginner"},
    ],
    "typography": [
        {"title": "Introduction to Typography", "platform": "Coursera (California Institute of Arts)", "level": "Beginner"},
        {"title": "Typography That Works", "platform": "Skillshare", "level": "Beginner"},
    ],
    "color theory": [
        {"title": "Fundamentals of Graphic Design", "platform": "Coursera (California Institute of Arts)", "level": "Beginner"},
        {"title": "Color Theory for Designers", "platform": "Skillshare", "level": "Beginner"},
    ],
    "branding": [
        {"title": "Branding and Marketing", "platform": "Coursera (IE Business School)", "level": "Intermediate"},
        {"title": "Brand Identity Design", "platform": "Skillshare", "level": "Intermediate"},
    ],
    "visual communication": [
        {"title": "Fundamentals of Graphic Design", "platform": "Coursera (California Institute of Arts)", "level": "Beginner"},
    ],
    "logo design": [
        {"title": "Logo Design Mastery in Adobe Illustrator", "platform": "Udemy", "level": "Beginner"},
    ],
    "print design": [
        {"title": "Adobe InDesign for Print and Digital Design", "platform": "Udemy", "level": "Beginner"},
    ],
    "digital design": [
        {"title": "Graphic Design Specialization", "platform": "Coursera (California Institute of Arts)", "level": "Beginner"},
    ],
    "creativity": [
        {"title": "Creative Problem Solving", "platform": "Coursera (University of Minnesota)", "level": "Beginner"},
    ],
    "layout design": [
        {"title": "Visual Elements of User Interface Design", "platform": "Coursera (California Institute of Arts)", "level": "Beginner"},
    ],
    "user research": [
        {"title": "User Research and Design", "platform": "Coursera (University of Michigan)", "level": "Intermediate"},
        {"title": "UX Research Methods", "platform": "LinkedIn Learning", "level": "Intermediate"},
    ],
    "wireframing": [
        {"title": "UX Design Fundamentals", "platform": "Coursera (California Institute of Arts)", "level": "Beginner"},
        {"title": "Figma Wireframing", "platform": "Udemy", "level": "Beginner"},
    ],
    "prototyping": [
        {"title": "UX Design Process: Empathize, Define, and Ideate", "platform": "Coursera (Google)", "level": "Beginner"},
    ],
    "usability testing": [
        {"title": "Research Design: Inquiry & Discovery", "platform": "Coursera", "level": "Intermediate"},
        {"title": "UX Research and Testing", "platform": "Udemy", "level": "Intermediate"},
    ],
    "adobe xd": [
        {"title": "Adobe XD Essentials", "platform": "Udemy", "level": "Beginner"},
        {"title": "Adobe XD Essential Training", "platform": "LinkedIn Learning", "level": "Beginner"},
    ],
    "information architecture": [
        {"title": "UX & Web Design Master Course", "platform": "Udemy", "level": "Intermediate"},
    ],
    "user personas": [
        {"title": "Google UX Design Certificate", "platform": "Coursera (Google)", "level": "Beginner"},
    ],
    "interaction design": [
        {"title": "Interaction Design Specialization", "platform": "Coursera (UC San Diego)", "level": "Intermediate"},
    ],
    "design thinking": [
        {"title": "Design Thinking", "platform": "Coursera (IDEO / University of Virginia)", "level": "Beginner"},
        {"title": "Human-Centred Design: an Introduction", "platform": "Coursera (UC San Diego)", "level": "Beginner"},
    ],
    "visual design": [
        {"title": "Visual Elements of User Interface Design", "platform": "Coursera (California Institute of Arts)", "level": "Beginner"},
    ],
    "video editing": [
        {"title": "Premiere Pro CC: The Complete Video Editing Guide", "platform": "Udemy", "level": "Beginner"},
        {"title": "Video Editing with DaVinci Resolve", "platform": "Udemy", "level": "Beginner"},
    ],
    "adobe premiere": [
        {"title": "Adobe Premiere Pro CC: Video Editing Masterclass", "platform": "Udemy", "level": "Beginner"},
        {"title": "Premiere Pro Essential Training", "platform": "LinkedIn Learning", "level": "Beginner"},
    ],
    "storytelling": [
        {"title": "The Art of Storytelling", "platform": "Coursera (ESCP)", "level": "Beginner"},
        {"title": "Visual Storytelling", "platform": "Skillshare", "level": "Beginner"},
    ],
    "content strategy": [
        {"title": "Content Strategy for Professionals", "platform": "Coursera (Northwestern University)", "level": "Intermediate"},
    ],
    "photography": [
        {"title": "Photography Basics and Beyond", "platform": "Coursera (Michigan State University)", "level": "Beginner"},
        {"title": "The Complete Photography Course", "platform": "Udemy", "level": "Beginner"},
    ],
    "youtube": [
        {"title": "YouTube Marketing", "platform": "Udemy", "level": "Beginner"},
        {"title": "YouTube Masterclass", "platform": "Udemy", "level": "Beginner"},
    ],
    "instagram": [
        {"title": "Social Media Marketing Mastery", "platform": "Udemy", "level": "Beginner"},
    ],
    "final cut pro": [
        {"title": "Final Cut Pro X - Video Editing Course", "platform": "Udemy", "level": "Beginner"},
    ],
    "scriptwriting": [
        {"title": "Screenwriting", "platform": "Coursera (Michigan State University)", "level": "Beginner"},
    ],
    "audience engagement": [
        {"title": "Social Media Marketing Specialization", "platform": "Coursera (Northwestern University)", "level": "Intermediate"},
    ],
    "color grading": [
        {"title": "DaVinci Resolve Color Grading", "platform": "Udemy", "level": "Intermediate"},
    ],
    "audio editing": [
        {"title": "Audio Production in Logic Pro X", "platform": "Udemy", "level": "Beginner"},
    ],
    "motion graphics": [
        {"title": "After Effects: Motion Graphics Masterclass", "platform": "Udemy", "level": "Intermediate"},
    ],
    "after effects": [
        {"title": "Adobe After Effects CC: Motion Graphics Masterclass", "platform": "Udemy", "level": "Intermediate"},
        {"title": "After Effects Essential Training", "platform": "LinkedIn Learning", "level": "Intermediate"},
    ],
    "davinci resolve": [
        {"title": "DaVinci Resolve 18 - Complete Video Editing", "platform": "Udemy", "level": "Beginner"},
    ],
    "project management": [
        {"title": "Project Management Principles and Practices", "platform": "Coursera (UC Irvine)", "level": "Beginner"},
        {"title": "Google Project Management Certificate", "platform": "Coursera (Google)", "level": "Beginner"},
    ],
    "adobe animate": [
        {"title": "Adobe Animate CC: Design Interactive Animations", "platform": "Udemy", "level": "Intermediate"},
    ],
    "blender": [
        {"title": "Complete Blender Creator: Learn 3D Modelling", "platform": "Udemy", "level": "Beginner"},
    ],
    "3d modeling": [
        {"title": "Complete Blender Creator", "platform": "Udemy", "level": "Beginner"},
        {"title": "Autodesk Maya: 3D Modeling Masterclass", "platform": "Udemy", "level": "Intermediate"},
    ],
    "rigging": [
        {"title": "Character Rigging in Blender", "platform": "Udemy", "level": "Intermediate"},
    ],
    "storyboarding": [
        {"title": "Storyboarding for Film and Animation", "platform": "Skillshare", "level": "Beginner"},
    ],
    "maya": [
        {"title": "Autodesk Maya: Complete Guide for Beginners", "platform": "Udemy", "level": "Intermediate"},
    ],
    "character design": [
        {"title": "Character Design for Animation", "platform": "Skillshare", "level": "Intermediate"},
    ],
    "compositing": [
        {"title": "Nuke for Compositing", "platform": "LinkedIn Learning", "level": "Advanced"},
    ],

    # ── Humanities & Social Sciences ───────────────────────────────────────
    "seo": [
        {"title": "SEO Specialization", "platform": "Coursera (UC Davis)", "level": "Intermediate"},
        {"title": "Complete SEO Course and ChatGPT", "platform": "Udemy", "level": "Beginner"},
        {"title": "SEO Fundamentals", "platform": "Google Digital Garage (Free)", "level": "Beginner"},
    ],
    "copywriting": [
        {"title": "The Complete Copywriting Course", "platform": "Udemy", "level": "Beginner"},
        {"title": "Copywriting Secrets", "platform": "Skillshare", "level": "Beginner"},
    ],
    "wordpress": [
        {"title": "WordPress for Beginners - Master WordPress Quickly", "platform": "Udemy", "level": "Beginner"},
    ],
    "blogging": [
        {"title": "Blogging for Business", "platform": "Coursera", "level": "Beginner"},
    ],
    "grammar": [
        {"title": "Good with Words: Writing and Editing", "platform": "Coursera (University of Michigan)", "level": "Beginner"},
    ],
    "journalism": [
        {"title": "Introduction to Journalism", "platform": "Coursera (University of Strathclyde)", "level": "Beginner"},
    ],
    "proofreading": [
        {"title": "Grammar and Punctuation", "platform": "Coursera (UC Santa Barbara)", "level": "Beginner"},
    ],
    "keyword research": [
        {"title": "Keyword Research Masterclass", "platform": "Udemy", "level": "Beginner"},
    ],
    "recruitment": [
        {"title": "Recruiting, Hiring, and Onboarding Employees", "platform": "Coursera (University of Minnesota)", "level": "Intermediate"},
    ],
    "talent acquisition": [
        {"title": "Talent Acquisition", "platform": "Coursera (HRCI)", "level": "Intermediate"},
    ],
    "employee relations": [
        {"title": "Human Resource Management", "platform": "Coursera (University of Minnesota)", "level": "Intermediate"},
    ],
    "payroll": [
        {"title": "Payroll Management", "platform": "Udemy", "level": "Beginner"},
    ],
    "performance management": [
        {"title": "Managing Employee Performance", "platform": "Coursera (University of Minnesota)", "level": "Intermediate"},
    ],
    "hris": [
        {"title": "HR Information Systems", "platform": "LinkedIn Learning", "level": "Intermediate"},
    ],
    "labor law": [
        {"title": "Employment Law Fundamentals", "platform": "Coursera", "level": "Intermediate"},
    ],
    "onboarding": [
        {"title": "Recruiting, Hiring, and Onboarding Employees", "platform": "Coursera (University of Minnesota)", "level": "Beginner"},
    ],
    "training and development": [
        {"title": "Learning and Development", "platform": "LinkedIn Learning", "level": "Intermediate"},
    ],
    "conflict resolution": [
        {"title": "Conflict Resolution Skills", "platform": "Coursera (UC Irvine)", "level": "Beginner"},
    ],
    "policy writing": [
        {"title": "Business Writing", "platform": "Coursera (University of Colorado Boulder)", "level": "Beginner"},
    ],
    "google ads": [
        {"title": "Google Ads Certification", "platform": "Google Skillshop (Free)", "level": "Beginner"},
        {"title": "The Complete Google Ads Masterclass", "platform": "Udemy", "level": "Beginner"},
    ],
    "social media marketing": [
        {"title": "Social Media Marketing Specialization", "platform": "Coursera (Northwestern University)", "level": "Intermediate"},
        {"title": "Meta Social Media Marketing Certificate", "platform": "Coursera (Meta)", "level": "Beginner"},
    ],
    "content marketing": [
        {"title": "Content Marketing", "platform": "HubSpot Academy (Free)", "level": "Beginner"},
    ],
    "email marketing": [
        {"title": "Email Marketing Certification", "platform": "HubSpot Academy (Free)", "level": "Beginner"},
        {"title": "Email Marketing Mastery", "platform": "Udemy", "level": "Beginner"},
    ],
    "market research": [
        {"title": "Market Research and Consumer Behaviour", "platform": "Coursera (IE Business School)", "level": "Intermediate"},
    ],
    "campaign management": [
        {"title": "Digital Marketing Specialization", "platform": "Coursera (University of Illinois)", "level": "Intermediate"},
    ],
    "crm": [
        {"title": "Salesforce Fundamentals", "platform": "Trailhead by Salesforce (Free)", "level": "Beginner"},
        {"title": "CRM Fundamentals", "platform": "HubSpot Academy (Free)", "level": "Beginner"},
    ],
    "curriculum design": [
        {"title": "Instructional Design and Technology", "platform": "Coursera", "level": "Intermediate"},
        {"title": "Learning Design and Technology", "platform": "edX (Purdue)", "level": "Intermediate"},
    ],
    "lesson planning": [
        {"title": "How to Teach Online: Synchronous Sessions", "platform": "Coursera (Commonwealth Education Trust)", "level": "Beginner"},
    ],
    "classroom management": [
        {"title": "Classroom Management", "platform": "Coursera (UC San Diego)", "level": "Beginner"},
    ],
    "assessment": [
        {"title": "Assessment for Learning", "platform": "Coursera (UNSW)", "level": "Intermediate"},
    ],
    "communication": [
        {"title": "Improving Communication Skills", "platform": "Coursera (University of Pennsylvania)", "level": "Beginner"},
    ],
    "pedagogy": [
        {"title": "Foundations of Teaching for Learning", "platform": "Coursera (Commonwealth Education Trust)", "level": "Beginner"},
    ],
    "educational technology": [
        {"title": "Learning Technologies", "platform": "Coursera", "level": "Intermediate"},
    ],
    "student engagement": [
        {"title": "Motivating Students", "platform": "Coursera (UC San Diego)", "level": "Beginner"},
    ],
    "differentiated instruction": [
        {"title": "Differentiated Instruction for Teaching", "platform": "Coursera", "level": "Intermediate"},
    ],
    "lms": [
        {"title": "Moodle LMS Training", "platform": "Udemy", "level": "Beginner"},
    ],
    "public speaking": [
        {"title": "Introduction to Public Speaking", "platform": "Coursera (University of Washington)", "level": "Beginner"},
    ],
    "counseling": [
        {"title": "Foundations of Counseling", "platform": "Coursera", "level": "Beginner"},
    ],
    "psychotherapy": [
        {"title": "Introduction to Psychology", "platform": "Coursera (Yale University)", "level": "Beginner"},
        {"title": "CBT Therapy Techniques", "platform": "Udemy", "level": "Intermediate"},
    ],
    "psychological assessment": [
        {"title": "Psychological First Aid", "platform": "Coursera (Johns Hopkins)", "level": "Beginner"},
    ],
    "cbt": [
        {"title": "CBT Therapy Techniques", "platform": "Udemy", "level": "Intermediate"},
        {"title": "Cognitive Behavioral Therapy (CBT) Certificate", "platform": "Udemy", "level": "Intermediate"},
    ],
    "mental health": [
        {"title": "Mental Health and Nutrition", "platform": "Coursera (Deakin University)", "level": "Beginner"},
        {"title": "Everyday Parenting: The ABCs of Child Rearing", "platform": "Coursera (Yale)", "level": "Beginner"},
    ],
    "diagnostic skills": [
        {"title": "Introduction to Clinical Psychology", "platform": "Coursera", "level": "Intermediate"},
    ],
    "empathy": [
        {"title": "Empathy and Emotional Intelligence at Work", "platform": "edX (UC Berkeley)", "level": "Beginner"},
    ],
    "case management": [
        {"title": "Social Work Practice", "platform": "Coursera", "level": "Intermediate"},
    ],
    "investigative reporting": [
        {"title": "Journalism Skills for Engaged Citizens", "platform": "Coursera (University of Melbourne)", "level": "Beginner"},
    ],
    "news writing": [
        {"title": "Introduction to Journalism", "platform": "Coursera (University of Strathclyde)", "level": "Beginner"},
    ],
    "interviewing": [
        {"title": "Journalism Skills for Engaged Citizens", "platform": "Coursera (University of Melbourne)", "level": "Beginner"},
    ],
    "fact-checking": [
        {"title": "Misinformation and Fact-Checking", "platform": "Coursera", "level": "Beginner"},
    ],
    "ap style": [
        {"title": "AP Style Guide Basics", "platform": "Poynter (Free)", "level": "Beginner"},
    ],
    "video journalism": [
        {"title": "Video Production", "platform": "Coursera (Michigan State University)", "level": "Beginner"},
    ],
    "advocacy": [
        {"title": "Social Welfare Policy and Services", "platform": "Coursera", "level": "Intermediate"},
    ],
    "community outreach": [
        {"title": "Community Engagement", "platform": "Coursera", "level": "Beginner"},
    ],
    "crisis intervention": [
        {"title": "Psychological First Aid", "platform": "Coursera (Johns Hopkins)", "level": "Beginner"},
    ],
    "cultural competency": [
        {"title": "Diversity, Equity and Inclusion in the Workplace", "platform": "Coursera (University of South Florida)", "level": "Beginner"},
    ],
    "ethics": [
        {"title": "Ethics in Science and Engineering", "platform": "edX (Purdue)", "level": "Beginner"},
    ],
    "legal research": [
        {"title": "An Introduction to American Law", "platform": "Coursera (University of Pennsylvania)", "level": "Beginner"},
    ],
    "case analysis": [
        {"title": "Critical Thinking and Problem Solving", "platform": "Coursera (Michigan State University)", "level": "Beginner"},
    ],
    "legal writing": [
        {"title": "Legal Writing", "platform": "Coursera (University of Michigan)", "level": "Intermediate"},
    ],
    "westlaw": [
        {"title": "Westlaw Legal Research", "platform": "Thomson Reuters Training (Free)", "level": "Beginner"},
    ],
    "lexisnexis": [
        {"title": "LexisNexis Legal Research", "platform": "LexisNexis Training (Free)", "level": "Beginner"},
    ],
    "contract review": [
        {"title": "Contract Law", "platform": "Coursera (Yale University)", "level": "Intermediate"},
    ],
    "critical thinking": [
        {"title": "Critical Thinking & Problem Solving", "platform": "Coursera (Rochester Institute of Technology)", "level": "Beginner"},
    ],
    "citation": [
        {"title": "Academic Writing Made Easy", "platform": "Udemy", "level": "Beginner"},
    ],
    "attention to detail": [
        {"title": "Work Smarter, Not Harder: Time Management", "platform": "Coursera (UC Irvine)", "level": "Beginner"},
    ],
    "policy knowledge": [
        {"title": "Public Policy Challenges of the 21st Century", "platform": "Coursera (University of Virginia)", "level": "Intermediate"},
    ],

    # ── CS & Tech (new roles) ──────────────────────────────────────────────
    "network security": [
        {"title": "Google Cybersecurity Certificate", "platform": "Coursera (Google)", "level": "Beginner"},
        {"title": "The Complete Cyber Security Course", "platform": "Udemy", "level": "Intermediate"},
    ],
    "penetration testing": [
        {"title": "Practical Ethical Hacking", "platform": "TCM Security (Udemy)", "level": "Intermediate"},
        {"title": "Penetration Testing and Ethical Hacking", "platform": "Coursera (EC-Council)", "level": "Intermediate"},
    ],
    "siem": [
        {"title": "Splunk Fundamentals 1", "platform": "Splunk Training (Free)", "level": "Beginner"},
        {"title": "SIEM with Splunk", "platform": "Udemy", "level": "Intermediate"},
    ],
    "firewalls": [
        {"title": "Network Security Fundamentals", "platform": "Coursera (Cisco)", "level": "Beginner"},
    ],
    "vulnerability assessment": [
        {"title": "Vulnerability Management", "platform": "Coursera (ISC2)", "level": "Intermediate"},
    ],
    "incident response": [
        {"title": "Incident Detection and Response", "platform": "Coursera (IBM)", "level": "Intermediate"},
    ],
    "cryptography": [
        {"title": "Cryptography I", "platform": "Coursera (Stanford)", "level": "Intermediate"},
        {"title": "Cryptography and Hashing Overview", "platform": "Udemy", "level": "Beginner"},
    ],
    "ethical hacking": [
        {"title": "CEH - Certified Ethical Hacker", "platform": "Udemy", "level": "Intermediate"},
        {"title": "Practical Ethical Hacking", "platform": "TCM Security", "level": "Intermediate"},
    ],
    "risk assessment": [
        {"title": "IT Risk Management", "platform": "Coursera (ISACA)", "level": "Intermediate"},
    ],
    "threat intelligence": [
        {"title": "Cyber Threat Intelligence", "platform": "Coursera (IBM)", "level": "Intermediate"},
    ],
    "wireshark": [
        {"title": "Wireshark for Beginners", "platform": "Udemy", "level": "Beginner"},
    ],
    "cost optimisation": [
        {"title": "AWS Cost Optimization", "platform": "AWS Training (Free)", "level": "Intermediate"},
    ],
    "serverless": [
        {"title": "AWS Lambda and Serverless Architecture", "platform": "Udemy", "level": "Intermediate"},
    ],
    "flutter": [
        {"title": "The Complete Flutter Development Bootcamp", "platform": "Udemy", "level": "Beginner"},
        {"title": "Flutter and Dart - The Complete Guide", "platform": "Udemy", "level": "Beginner"},
    ],
    "react native": [
        {"title": "React Native - The Practical Guide", "platform": "Udemy", "level": "Intermediate"},
    ],
    "swift": [
        {"title": "iOS & Swift - The Complete iOS App Development Bootcamp", "platform": "Udemy", "level": "Beginner"},
    ],
    "kotlin": [
        {"title": "Android Kotlin Development Masterclass", "platform": "Udemy", "level": "Beginner"},
    ],
    "android": [
        {"title": "Android App Development Masterclass", "platform": "Udemy", "level": "Beginner"},
    ],
    "ios": [
        {"title": "iOS App Development with Swift", "platform": "Coursera (University of Toronto)", "level": "Beginner"},
    ],
    "app deployment": [
        {"title": "Publishing to Google Play and App Store", "platform": "Udemy", "level": "Beginner"},
    ],
    "dart": [
        {"title": "Dart and Flutter Basics", "platform": "Udemy", "level": "Beginner"},
    ],
    "firebase": [
        {"title": "Firebase in a Weekend (Android)", "platform": "Udacity (Free)", "level": "Beginner"},
    ],
    "mongodb": [
        {"title": "MongoDB - The Complete Developer's Guide", "platform": "Udemy", "level": "Intermediate"},
        {"title": "MongoDB Basics", "platform": "MongoDB University (Free)", "level": "Beginner"},
    ],
    "unity": [
        {"title": "Complete C# Unity Game Developer 3D", "platform": "Udemy", "level": "Beginner"},
        {"title": "Unity Certified User Programmer", "platform": "Unity Learn (Free)", "level": "Intermediate"},
    ],
    "unreal engine": [
        {"title": "Unreal Engine 5: The Complete Beginner's Course", "platform": "Udemy", "level": "Beginner"},
    ],
    "c#": [
        {"title": "C# Basics for Beginners", "platform": "Udemy", "level": "Beginner"},
        {"title": "C# Programming for Unity Game Development", "platform": "Coursera (UC Colorado)", "level": "Beginner"},
    ],
    "c++": [
        {"title": "Beginning C++ Programming - From Beginner to Beyond", "platform": "Udemy", "level": "Beginner"},
    ],
    "game physics": [
        {"title": "Physics for Game Developers", "platform": "Udemy", "level": "Intermediate"},
    ],
    "shader programming": [
        {"title": "Unity Shaders and Effects Cookbook", "platform": "Udemy", "level": "Advanced"},
    ],
    "ai for games": [
        {"title": "Artificial Intelligence for Games", "platform": "Udemy", "level": "Intermediate"},
    ],
    "multiplayer networking": [
        {"title": "Unity Multiplayer Games", "platform": "Udemy", "level": "Advanced"},
    ],
    "manual testing": [
        {"title": "Software Testing Masterclass", "platform": "Udemy", "level": "Beginner"},
    ],
    "automated testing": [
        {"title": "Selenium WebDriver with Python", "platform": "Udemy", "level": "Intermediate"},
    ],
    "selenium": [
        {"title": "Selenium WebDriver with Python Bootcamp", "platform": "Udemy", "level": "Intermediate"},
    ],
    "jira": [
        {"title": "Agile Project Management with JIRA", "platform": "Udemy", "level": "Beginner"},
    ],
    "test planning": [
        {"title": "ISTQB Foundation Level Certification", "platform": "Udemy", "level": "Beginner"},
    ],
    "api testing": [
        {"title": "REST API Testing with Postman", "platform": "Udemy", "level": "Intermediate"},
    ],
    "performance testing": [
        {"title": "JMeter - Step by Step for Beginners", "platform": "Udemy", "level": "Intermediate"},
    ],
    "bug tracking": [
        {"title": "Bug Tracking with JIRA", "platform": "Udemy", "level": "Beginner"},
    ],
    "postman": [
        {"title": "Postman Beginner's Course - API Testing", "platform": "Udemy", "level": "Beginner"},
    ],
    "regression testing": [
        {"title": "Software Testing Bootcamp", "platform": "Udemy", "level": "Beginner"},
    ],
    "mysql": [
        {"title": "MySQL Bootcamp: Go from SQL Beginner to Expert", "platform": "Udemy", "level": "Beginner"},
    ],
    "database design": [
        {"title": "Database Design Fundamentals", "platform": "Coursera (UC Davis)", "level": "Beginner"},
    ],
    "performance tuning": [
        {"title": "SQL Performance Tuning", "platform": "Udemy", "level": "Intermediate"},
    ],
    "backup and recovery": [
        {"title": "Database Administration Essentials", "platform": "Coursera (Oracle)", "level": "Intermediate"},
    ],
    "indexing": [
        {"title": "Database Indexing Explained", "platform": "Udemy", "level": "Intermediate"},
    ],
    "query optimisation": [
        {"title": "SQL Query Optimization Masterclass", "platform": "Udemy", "level": "Intermediate"},
    ],
    "oracle": [
        {"title": "Oracle Database 12c SQL", "platform": "Udemy", "level": "Intermediate"},
    ],
    "agile": [
        {"title": "Agile with Atlassian JIRA", "platform": "Coursera (Atlassian)", "level": "Beginner"},
        {"title": "Agile Project Management", "platform": "Coursera (Google)", "level": "Beginner"},
    ],
    "scrum": [
        {"title": "Scrum Master Certification Preparation", "platform": "Udemy", "level": "Beginner"},
    ],
    "stakeholder management": [
        {"title": "Stakeholder Management", "platform": "Coursera (University of Maryland)", "level": "Intermediate"},
    ],
    "ms project": [
        {"title": "Microsoft Project Training", "platform": "Udemy", "level": "Beginner"},
    ],
    "pmp certification": [
        {"title": "PMP Exam Prep Seminar", "platform": "Udemy", "level": "Advanced"},
    ],
    "solidity": [
        {"title": "Ethereum and Solidity: The Complete Developer's Guide", "platform": "Udemy", "level": "Intermediate"},
    ],
    "ethereum": [
        {"title": "Blockchain and Bitcoin Fundamentals", "platform": "Udemy", "level": "Beginner"},
    ],
    "smart contracts": [
        {"title": "Smart Contracts with Solidity", "platform": "Udemy", "level": "Intermediate"},
    ],
    "web3.js": [
        {"title": "Ethereum Blockchain Developer Bootcamp with Solidity", "platform": "Udemy", "level": "Intermediate"},
    ],
    "defi": [
        {"title": "DeFi and the Future of Finance", "platform": "Coursera (Duke University)", "level": "Intermediate"},
    ],
    "hardhat": [
        {"title": "Hardhat Tutorial for Beginners", "platform": "YouTube (Free)", "level": "Intermediate"},
    ],
    "truffle": [
        {"title": "Truffle Framework for Blockchain Development", "platform": "Udemy", "level": "Intermediate"},
    ],
    "c": [
        {"title": "C Programming For Beginners", "platform": "Udemy", "level": "Beginner"},
    ],
    "microcontrollers": [
        {"title": "Embedded Systems Bare-Metal Programming", "platform": "Udemy", "level": "Intermediate"},
    ],
    "arduino": [
        {"title": "Arduino Step by Step: Your Complete Guide", "platform": "Udemy", "level": "Beginner"},
    ],
    "raspberry pi": [
        {"title": "Raspberry Pi Full Stack", "platform": "Udemy", "level": "Beginner"},
    ],
    "rtos": [
        {"title": "Mastering RTOS: Hands On FreeRTOS", "platform": "Udemy", "level": "Intermediate"},
    ],
    "hardware interfacing": [
        {"title": "Embedded Systems Programming", "platform": "Coursera (University of Colorado)", "level": "Intermediate"},
    ],
    "fpga": [
        {"title": "FPGA Design for Embedded Systems", "platform": "Coursera (University of Colorado)", "level": "Advanced"},
    ],
    "assembly language": [
        {"title": "x86 Assembly Language and Shellcoding", "platform": "Udemy", "level": "Advanced"},
    ],
    "reinforcement learning": [
        {"title": "Reinforcement Learning Specialization", "platform": "Coursera (University of Alberta)", "level": "Advanced"},
    ],
    "computer vision": [
        {"title": "Deep Learning and Computer Vision", "platform": "Coursera (DeepLearning.AI)", "level": "Intermediate"},
        {"title": "OpenCV Python Bootcamp", "platform": "Udemy", "level": "Intermediate"},
    ],
    "mathematics": [
        {"title": "Mathematics for Machine Learning Specialization", "platform": "Coursera (Imperial College London)", "level": "Intermediate"},
    ],

    # ── Science (new roles) ────────────────────────────────────────────────
    "genetic engineering": [
        {"title": "Genetics and Society", "platform": "Coursera (Duke University)", "level": "Beginner"},
    ],
    "crispr": [
        {"title": "Genomic Data Science Specialization", "platform": "Coursera (Johns Hopkins)", "level": "Intermediate"},
    ],
    "fermentation": [
        {"title": "Fermentation Biotechnology", "platform": "Coursera", "level": "Intermediate"},
    ],
    "protein purification": [
        {"title": "Biochemistry: Biomolecules", "platform": "edX (MIT)", "level": "Intermediate"},
    ],
    "bioinformatics": [
        {"title": "Bioinformatics Specialization", "platform": "Coursera (UC San Diego)", "level": "Intermediate"},
        {"title": "Python for Bioinformatics", "platform": "Udemy", "level": "Beginner"},
    ],
    "biostatistics": [
        {"title": "Biostatistics in Public Health", "platform": "Coursera (Johns Hopkins)", "level": "Intermediate"},
    ],
    "sas": [
        {"title": "SAS Certification Prep: SAS Base Programming", "platform": "SAS Training (Free)", "level": "Intermediate"},
    ],
    "stata": [
        {"title": "Stata for Researchers", "platform": "Udemy", "level": "Intermediate"},
    ],
    "public health": [
        {"title": "Introduction to Public Health", "platform": "Coursera (Johns Hopkins)", "level": "Beginner"},
    ],
    "epidemiological modelling": [
        {"title": "Epidemics - the Dynamics of Infectious Diseases", "platform": "Coursera (Penn State)", "level": "Intermediate"},
    ],
    "disease surveillance": [
        {"title": "Epidemiology in Public Health Practice", "platform": "Coursera (Johns Hopkins)", "level": "Intermediate"},
    ],
    "survey design": [
        {"title": "Survey Data Collection and Analytics", "platform": "Coursera (University of Maryland)", "level": "Intermediate"},
    ],
    "neuroscience": [
        {"title": "Neuroscience Fundamentals", "platform": "edX (MIT)", "level": "Beginner"},
        {"title": "Understanding the Brain", "platform": "Coursera (University of Chicago)", "level": "Beginner"},
    ],
    "fmri": [
        {"title": "Principles of fMRI", "platform": "Coursera (Johns Hopkins)", "level": "Advanced"},
    ],
    "eeg": [
        {"title": "EEG Signal Processing and Classification", "platform": "Udemy", "level": "Intermediate"},
    ],
    "field mapping": [
        {"title": "Field Methods in Ecology", "platform": "Coursera", "level": "Intermediate"},
    ],
    "geochemistry": [
        {"title": "Introduction to Geochemistry", "platform": "edX", "level": "Intermediate"},
    ],
    "stratigraphy": [
        {"title": "Earth History and Climate", "platform": "Coursera (Yale)", "level": "Beginner"},
    ],
    "genomics": [
        {"title": "Genomic Data Science Specialization", "platform": "Coursera (Johns Hopkins)", "level": "Intermediate"},
    ],
    "sequence analysis": [
        {"title": "Bioinformatics Algorithms", "platform": "Coursera (UC San Diego)", "level": "Intermediate"},
    ],
    "blast": [
        {"title": "Bioinformatics for Beginners", "platform": "Coursera (UC San Diego)", "level": "Beginner"},
    ],
    "databases": [
        {"title": "Databases and SQL for Data Science", "platform": "Coursera (IBM)", "level": "Beginner"},
    ],
    "drug development": [
        {"title": "Drug Discovery and Development", "platform": "Coursera (UC San Diego)", "level": "Intermediate"},
    ],
    "pharmacokinetics": [
        {"title": "Pharmacology", "platform": "Coursera (University of Pennsylvania)", "level": "Intermediate"},
    ],
    "scuba diving": [
        {"title": "PADI Open Water Diver Certification", "platform": "PADI (In-person)", "level": "Beginner"},
    ],
    "taxonomy": [
        {"title": "Biodiversity and Conservation", "platform": "Coursera", "level": "Beginner"},
    ],
    "soil science": [
        {"title": "Our Earth: Its Climate, History, and Processes", "platform": "Coursera (University of Manchester)", "level": "Beginner"},
    ],
    "crop science": [
        {"title": "Agriculture, Economics and Nature", "platform": "Coursera (University of Western Australia)", "level": "Beginner"},
    ],
    "agronomy": [
        {"title": "Sustainable Agricultural Land Management", "platform": "Coursera (University of Florida)", "level": "Beginner"},
    ],
    "pest management": [
        {"title": "Integrated Pest Management", "platform": "edX", "level": "Intermediate"},
    ],
    "food chemistry": [
        {"title": "Science and Cooking", "platform": "edX (Harvard)", "level": "Beginner"},
    ],
    "haccp": [
        {"title": "HACCP Food Safety Management", "platform": "Udemy", "level": "Beginner"},
    ],
    "sensory evaluation": [
        {"title": "Food Science Fundamentals", "platform": "edX", "level": "Beginner"},
    ],
    "food microbiology": [
        {"title": "Bacteria and Chronic Infections", "platform": "Coursera (University of Copenhagen)", "level": "Intermediate"},
    ],
    "nutrition": [
        {"title": "Nutrition and Health", "platform": "Coursera (Wageningen University)", "level": "Beginner"},
    ],
    "product development": [
        {"title": "Product Development", "platform": "Coursera (University of Michigan)", "level": "Intermediate"},
    ],
    "materials characterisation": [
        {"title": "Materials Science and Engineering", "platform": "edX (MIT)", "level": "Intermediate"},
    ],
    "sem": [
        {"title": "Electron Microscopy", "platform": "Coursera", "level": "Advanced"},
    ],
    "xrd": [
        {"title": "Introduction to Materials Science", "platform": "edX", "level": "Intermediate"},
    ],
    "polymer science": [
        {"title": "Polymer Chemistry", "platform": "Coursera", "level": "Intermediate"},
    ],
    "nanotechnology": [
        {"title": "Nanotechnology and Nanosensors", "platform": "Coursera (Technion)", "level": "Intermediate"},
    ],

    # ── Arts & Design (new roles) ──────────────────────────────────────────
    "sketching": [
        {"title": "Sketching for Beginners", "platform": "Skillshare", "level": "Beginner"},
        {"title": "Fashion Sketching and Illustration", "platform": "Udemy", "level": "Beginner"},
    ],
    "pattern making": [
        {"title": "Sewing and Pattern Making", "platform": "Udemy", "level": "Beginner"},
    ],
    "garment construction": [
        {"title": "Sewing Fundamentals", "platform": "Skillshare", "level": "Beginner"},
    ],
    "fashion illustration": [
        {"title": "Fashion Design: Complete Guide", "platform": "Udemy", "level": "Beginner"},
    ],
    "trend analysis": [
        {"title": "Fashion as Design", "platform": "Coursera (MoMA)", "level": "Beginner"},
    ],
    "textile knowledge": [
        {"title": "Textile Manufacturing Technology", "platform": "edX (IIT Delhi)", "level": "Beginner"},
    ],
    "draping": [
        {"title": "Draping and Fashion Design", "platform": "Udemy", "level": "Intermediate"},
    ],
    "sewing": [
        {"title": "Learn to Sew - Basic Sewing Skills", "platform": "Udemy", "level": "Beginner"},
    ],
    "clo 3d": [
        {"title": "CLO 3D Fashion Design", "platform": "Udemy", "level": "Intermediate"},
    ],
    "portfolio development": [
        {"title": "Building a Creative Portfolio", "platform": "Skillshare", "level": "Beginner"},
    ],
    "autocad": [
        {"title": "AutoCAD 2024 Beginners Course", "platform": "Udemy", "level": "Beginner"},
        {"title": "AutoCAD Essential Training", "platform": "LinkedIn Learning", "level": "Beginner"},
    ],
    "sketchup": [
        {"title": "SketchUp for Interior Design", "platform": "Udemy", "level": "Beginner"},
    ],
    "3d rendering": [
        {"title": "Interior Design 3D Rendering with V-Ray", "platform": "Udemy", "level": "Intermediate"},
    ],
    "space planning": [
        {"title": "Interior Design Fundamentals", "platform": "Coursera", "level": "Beginner"},
    ],
    "revit": [
        {"title": "Revit Architecture Fundamentals", "platform": "Udemy", "level": "Intermediate"},
    ],
    "material selection": [
        {"title": "Interior Architecture and Design", "platform": "Coursera", "level": "Beginner"},
    ],
    "lighting design": [
        {"title": "Architectural Lighting Design", "platform": "Udemy", "level": "Intermediate"},
    ],
    "furniture design": [
        {"title": "Product Design with Sketch", "platform": "Skillshare", "level": "Beginner"},
    ],
    "adobe lightroom": [
        {"title": "Adobe Lightroom Classic CC - Photo Editing Masterclass", "platform": "Udemy", "level": "Beginner"},
    ],
    "photo editing": [
        {"title": "Adobe Lightroom and Photoshop Masterclass", "platform": "Udemy", "level": "Beginner"},
    ],
    "composition": [
        {"title": "Photography Masterclass", "platform": "Udemy", "level": "Beginner"},
    ],
    "portrait photography": [
        {"title": "Portrait Photography Masterclass", "platform": "Udemy", "level": "Intermediate"},
    ],
    "commercial photography": [
        {"title": "Commercial Photography for Business", "platform": "Udemy", "level": "Intermediate"},
    ],
    "capture one": [
        {"title": "Capture One Pro Masterclass", "platform": "Udemy", "level": "Intermediate"},
    ],
    "procreate": [
        {"title": "Procreate Illustration Masterclass", "platform": "Udemy", "level": "Beginner"},
    ],
    "drawing": [
        {"title": "Drawing Fundamentals", "platform": "Skillshare", "level": "Beginner"},
    ],
    "digital painting": [
        {"title": "Digital Painting for Beginners", "platform": "Udemy", "level": "Beginner"},
    ],
    "daw": [
        {"title": "Music Production in Logic Pro X", "platform": "Udemy", "level": "Beginner"},
    ],
    "ableton live": [
        {"title": "Ableton Live 11 - Complete Course", "platform": "Udemy", "level": "Beginner"},
    ],
    "fl studio": [
        {"title": "FL Studio Mega Producer Course", "platform": "Udemy", "level": "Beginner"},
    ],
    "mixing": [
        {"title": "Audio Mixing Bootcamp", "platform": "Udemy", "level": "Intermediate"},
    ],
    "mastering": [
        {"title": "Audio Mastering in Logic Pro X", "platform": "Udemy", "level": "Intermediate"},
    ],
    "music theory": [
        {"title": "Fundamentals of Music Theory", "platform": "Coursera (University of Edinburgh)", "level": "Beginner"},
    ],
    "sound design": [
        {"title": "Sound Design and Music Production", "platform": "Udemy", "level": "Intermediate"},
    ],
    "recording": [
        {"title": "Home Recording Studio Mastery", "platform": "Udemy", "level": "Beginner"},
    ],
    "logic pro": [
        {"title": "Logic Pro X - Music Production Masterclass", "platform": "Udemy", "level": "Beginner"},
    ],
    "midi": [
        {"title": "MIDI Music Production", "platform": "Udemy", "level": "Beginner"},
    ],
    "arrangement": [
        {"title": "Music Arrangement and Production", "platform": "Coursera (Berklee)", "level": "Intermediate"},
    ],
    "audio engineering": [
        {"title": "Complete Audio Engineering Course", "platform": "Udemy", "level": "Intermediate"},
    ],
    "music composition": [
        {"title": "Developing Your Musicianship", "platform": "Coursera (Berklee)", "level": "Beginner"},
    ],
    "creative direction": [
        {"title": "Design Leadership", "platform": "Coursera", "level": "Intermediate"},
    ],
    "team leadership": [
        {"title": "Leading Teams", "platform": "Coursera (University of Michigan)", "level": "Intermediate"},
    ],
    "game design": [
        {"title": "Game Design and Development Specialization", "platform": "Coursera (Michigan State)", "level": "Beginner"},
    ],
    "level design": [
        {"title": "Game Level Design", "platform": "Udemy", "level": "Intermediate"},
    ],
    "player experience": [
        {"title": "Game Design: Art and Concepts", "platform": "Coursera (California Arts)", "level": "Beginner"},
    ],
    "user testing": [
        {"title": "UX Research and Testing", "platform": "Udemy", "level": "Intermediate"},
    ],
    "product strategy": [
        {"title": "Digital Product Management", "platform": "Coursera (University of Virginia)", "level": "Intermediate"},
    ],
    "sketch": [
        {"title": "Sketch App from A to Z", "platform": "Udemy", "level": "Beginner"},
    ],
    "cinematography": [
        {"title": "Cinematography Masterclass", "platform": "Udemy", "level": "Intermediate"},
    ],
    "directing": [
        {"title": "Film Directing Fundamentals", "platform": "Udemy", "level": "Intermediate"},
    ],
    "production management": [
        {"title": "Film Production and Management", "platform": "Coursera", "level": "Intermediate"},
    ],
    "casting": [
        {"title": "Acting for Film", "platform": "Coursera", "level": "Beginner"},
    ],

    # ── Humanities (new roles) ─────────────────────────────────────────────
    "econometrics": [
        {"title": "Econometrics: Methods and Applications", "platform": "Coursera (Erasmus University)", "level": "Intermediate"},
    ],
    "economic modelling": [
        {"title": "Macroeconomic Analysis", "platform": "Coursera", "level": "Intermediate"},
    ],
    "forecasting": [
        {"title": "Practical Time Series Analysis", "platform": "Coursera (The State University of New York)", "level": "Intermediate"},
    ],
    "political analysis": [
        {"title": "Introduction to Political Science", "platform": "Coursera", "level": "Beginner"},
    ],
    "qualitative research": [
        {"title": "Qualitative Research Methods", "platform": "Coursera (University of Amsterdam)", "level": "Beginner"},
    ],
    "event management": [
        {"title": "Event Planning and Management", "platform": "Coursera", "level": "Beginner"},
        {"title": "Event Management & Event Marketing", "platform": "Udemy", "level": "Beginner"},
    ],
    "vendor negotiation": [
        {"title": "Successful Negotiation", "platform": "Coursera (University of Michigan)", "level": "Intermediate"},
    ],
    "logistics": [
        {"title": "Supply Chain Management Specialization", "platform": "Coursera (Rutgers)", "level": "Intermediate"},
    ],
    "client management": [
        {"title": "Client Relations Management", "platform": "LinkedIn Learning", "level": "Beginner"},
    ],
    "time management": [
        {"title": "Work Smarter, Not Harder: Time Management", "platform": "Coursera (UC Irvine)", "level": "Beginner"},
    ],
    "translation": [
        {"title": "Machine Translation", "platform": "Coursera", "level": "Intermediate"},
        {"title": "Professional Translation Skills", "platform": "Udemy", "level": "Beginner"},
    ],
    "bilingual proficiency": [
        {"title": "Language Learning with Duolingo or Babbel", "platform": "Duolingo (Free)", "level": "Beginner"},
    ],
    "cat tools": [
        {"title": "Introduction to CAT Tools (SDL Trados)", "platform": "Udemy", "level": "Beginner"},
    ],
    "terminology management": [
        {"title": "Translation Project Management", "platform": "Udemy", "level": "Intermediate"},
    ],
    "subject matter expertise": [
        {"title": "Specialised Translation", "platform": "Coursera", "level": "Intermediate"},
    ],
    "media relations": [
        {"title": "Public Relations", "platform": "Coursera (University of Amsterdam)", "level": "Beginner"},
    ],
    "press release writing": [
        {"title": "PR Writing Masterclass", "platform": "Udemy", "level": "Beginner"},
    ],
    "crisis management": [
        {"title": "Crisis Communication", "platform": "Coursera", "level": "Intermediate"},
    ],
    "brand management": [
        {"title": "Brand Management: Aligning Business, Brand and Behaviour", "platform": "Coursera (University of London)", "level": "Intermediate"},
    ],
    "urban design": [
        {"title": "Urban Design and the Future of Cities", "platform": "edX (MIT)", "level": "Beginner"},
    ],
    "zoning regulations": [
        {"title": "Land Use Planning and Urban Development", "platform": "Coursera", "level": "Intermediate"},
    ],
    "community engagement": [
        {"title": "Community Engagement and Impact", "platform": "Coursera", "level": "Beginner"},
    ],
    "historical research": [
        {"title": "Introduction to Research Methods", "platform": "Coursera (Johns Hopkins)", "level": "Beginner"},
    ],
    "archival research": [
        {"title": "Archives and Records Management", "platform": "Coursera", "level": "Beginner"},
    ],
    "teaching": [
        {"title": "Foundations of Teaching for Learning", "platform": "Coursera (Commonwealth Education Trust)", "level": "Beginner"},
    ],
    "documentation": [
        {"title": "Technical Writing Fundamentals", "platform": "Coursera (Google)", "level": "Beginner"},
    ],
    "cataloguing": [
        {"title": "Library Science Fundamentals", "platform": "Coursera", "level": "Beginner"},
    ],
    "information management": [
        {"title": "Information and Digital Literacy", "platform": "Coursera", "level": "Beginner"},
    ],
    "digital archiving": [
        {"title": "Digital Preservation", "platform": "Coursera", "level": "Intermediate"},
    ],
    "library management systems": [
        {"title": "Library Management with Koha", "platform": "Udemy", "level": "Beginner"},
    ],
    "metadata": [
        {"title": "Metadata and Organizing Information", "platform": "Coursera", "level": "Beginner"},
    ],
    "information literacy": [
        {"title": "Introduction to Information Literacy", "platform": "edX", "level": "Beginner"},
    ],
    "customer service": [
        {"title": "Customer Service Fundamentals", "platform": "Coursera (CVS Health)", "level": "Beginner"},
    ],
    "fundraising": [
        {"title": "Fundraising and Development", "platform": "Coursera", "level": "Beginner"},
    ],
    "volunteer management": [
        {"title": "Nonprofit Management", "platform": "Coursera", "level": "Intermediate"},
    ],
}


def get_courses_for_skills(missing_skills: list[str]) -> dict[str, list[dict]]:
    """Return course recommendations for a list of missing skills."""
    result = {}
    for skill in missing_skills:
        key = skill.lower()
        if key in COURSE_CATALOG:
            result[skill] = COURSE_CATALOG[key]
        else:
            result[skill] = [{"title": f"Search '{skill}' on Coursera or Udemy", "platform": "Multiple platforms", "level": "Varies"}]
    return result
