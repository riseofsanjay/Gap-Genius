"""
Sample corpus + skill/role definitions for all fields:
  - Computer Science & Technology
  - Science & Research
  - Arts & Design
  - Humanities & Social Sciences
"""

import pandas as pd
import random

random.seed(42)

# ── Role categories ────────────────────────────────────────────────────────
ROLE_CATEGORIES = {
    "Computer Science & Technology": [
        "Data Scientist", "ML Engineer", "Data Analyst",
        "Backend Developer", "Frontend Developer", "DevOps Engineer",
        "NLP Researcher", "Cybersecurity Analyst", "Cloud Architect",
        "Mobile App Developer", "Full Stack Developer", "Game Developer",
        "Software QA Engineer", "Database Administrator", "IT Project Manager",
        "Blockchain Developer", "Embedded Systems Engineer", "AI Researcher",
    ],
    "Science & Research": [
        "Research Scientist", "Environmental Scientist", "Biomedical Analyst",
        "Physics Researcher", "Chemistry Analyst", "Biotechnologist",
        "Epidemiologist", "Neuroscientist", "Geologist",
        "Bioinformatician", "Pharmacologist", "Marine Biologist",
        "Agricultural Scientist", "Food Scientist", "Materials Scientist",
    ],
    "Arts & Design": [
        "Graphic Designer", "UX Designer", "Content Creator",
        "Video Editor", "Animator", "Fashion Designer",
        "Interior Designer", "Photographer", "Illustrator",
        "Music Producer", "Art Director", "Game Designer",
        "Product Designer", "Brand Strategist", "Film Director",
    ],
    "Humanities & Social Sciences": [
        "Content Writer", "HR Manager", "Marketing Specialist",
        "Teacher / Educator", "Psychologist", "Journalist",
        "Social Worker", "Legal Researcher", "Economist",
        "Political Scientist", "Event Planner", "Translator / Interpreter",
        "Public Relations Specialist", "Urban Planner", "Policy Analyst",
        "Historian", "Librarian", "Nonprofit Manager",
    ],
}

CANONICAL_ROLES = [role for roles in ROLE_CATEGORIES.values() for role in roles]
NUM_CANONICAL_ROLES = len(CANONICAL_ROLES)

# ── Skills per role ────────────────────────────────────────────────────────
ROLE_SKILLS = {

    # ── Computer Science & Technology ──────────────────────────────────────
    "Data Scientist": [
        "Python", "machine learning", "deep learning", "statistics",
        "data visualization", "SQL", "TensorFlow", "PyTorch", "pandas",
        "scikit-learn", "R", "feature engineering", "model evaluation",
    ],
    "ML Engineer": [
        "Python", "PyTorch", "TensorFlow", "machine learning", "MLOps",
        "model deployment", "Docker", "Kubernetes", "REST API", "Git",
        "feature engineering", "CI/CD", "cloud computing",
    ],
    "Data Analyst": [
        "SQL", "Excel", "data visualization", "Tableau", "Power BI",
        "Python", "statistics", "reporting", "ETL", "data cleaning",
        "business intelligence", "A/B testing", "dashboard design",
    ],
    "Backend Developer": [
        "Python", "Java", "SQL", "REST API", "microservices", "Docker",
        "Git", "PostgreSQL", "Redis", "Django", "Flask", "authentication",
        "CI/CD", "unit testing", "system design",
    ],
    "Frontend Developer": [
        "JavaScript", "React", "TypeScript", "HTML", "CSS", "Redux",
        "Git", "responsive design", "REST API", "Vue.js", "webpack",
        "Figma", "accessibility", "testing",
    ],
    "DevOps Engineer": [
        "Docker", "Kubernetes", "AWS", "CI/CD", "Linux", "Git",
        "Terraform", "Ansible", "monitoring", "Jenkins", "bash scripting",
        "networking", "security", "Prometheus",
    ],
    "NLP Researcher": [
        "Python", "NLP", "BERT", "transformers", "PyTorch", "deep learning",
        "text classification", "named entity recognition", "Hugging Face",
        "spaCy", "NLTK", "research", "statistical analysis", "Git",
    ],
    "Cybersecurity Analyst": [
        "network security", "penetration testing", "SIEM", "firewalls",
        "vulnerability assessment", "incident response", "Python",
        "Linux", "cryptography", "ethical hacking", "risk assessment",
        "compliance", "threat intelligence", "Wireshark",
    ],
    "Cloud Architect": [
        "AWS", "Azure", "GCP", "cloud computing", "Terraform", "Docker",
        "Kubernetes", "networking", "security", "system design",
        "CI/CD", "microservices", "cost optimisation", "serverless",
    ],
    "Mobile App Developer": [
        "Flutter", "React Native", "Swift", "Kotlin", "Java",
        "REST API", "Git", "UI design", "Firebase", "Android",
        "iOS", "app deployment", "debugging", "Dart",
    ],
    "Full Stack Developer": [
        "JavaScript", "React", "Node.js", "Python", "SQL", "REST API",
        "HTML", "CSS", "Docker", "Git", "MongoDB", "authentication",
        "cloud computing", "CI/CD",
    ],
    "Game Developer": [
        "Unity", "Unreal Engine", "C#", "C++", "3D modeling",
        "game physics", "animation", "Git", "Python", "shader programming",
        "AI for games", "multiplayer networking", "UI design",
    ],
    "Software QA Engineer": [
        "manual testing", "automated testing", "Selenium", "Python",
        "JIRA", "test planning", "API testing", "performance testing",
        "bug tracking", "Git", "CI/CD", "Postman", "regression testing",
    ],
    "Database Administrator": [
        "SQL", "PostgreSQL", "MySQL", "MongoDB", "database design",
        "performance tuning", "backup and recovery", "security",
        "Oracle", "indexing", "query optimisation", "ETL", "Linux",
    ],
    "IT Project Manager": [
        "project management", "Agile", "Scrum", "JIRA", "risk management",
        "communication", "stakeholder management", "budgeting",
        "leadership", "MS Project", "PMP certification", "documentation",
    ],
    "Blockchain Developer": [
        "Solidity", "Ethereum", "smart contracts", "Python", "JavaScript",
        "Web3.js", "cryptography", "DeFi", "NFT", "Git",
        "Hardhat", "Truffle", "distributed systems",
    ],
    "Embedded Systems Engineer": [
        "C", "C++", "microcontrollers", "Arduino", "Raspberry Pi",
        "RTOS", "hardware interfacing", "UART", "SPI", "I2C",
        "circuit design", "FPGA", "debugging", "assembly language",
    ],
    "AI Researcher": [
        "Python", "PyTorch", "TensorFlow", "deep learning", "reinforcement learning",
        "research", "scientific writing", "statistics", "mathematics",
        "computer vision", "NLP", "literature review", "LaTeX", "Git",
    ],

    # ── Science & Research ─────────────────────────────────────────────────
    "Research Scientist": [
        "scientific writing", "literature review", "data analysis",
        "statistics", "research methodology", "Python", "R", "SPSS",
        "experimental design", "grant writing", "peer review",
        "lab techniques", "data interpretation",
    ],
    "Environmental Scientist": [
        "GIS", "ArcGIS", "environmental assessment", "field sampling",
        "data analysis", "report writing", "scientific writing",
        "regulatory compliance", "remote sensing", "R", "statistics",
        "environmental impact assessment", "ecology",
    ],
    "Biomedical Analyst": [
        "PCR", "cell culture", "microscopy", "ELISA", "data analysis",
        "statistics", "lab safety", "medical terminology", "immunoassay",
        "clinical trials", "scientific writing", "biochemistry", "Excel",
    ],
    "Physics Researcher": [
        "MATLAB", "Python", "scientific writing", "data analysis",
        "research methodology", "LaTeX", "experimental design",
        "simulation", "statistics", "literature review", "optics",
        "quantum mechanics", "peer review",
    ],
    "Chemistry Analyst": [
        "HPLC", "spectroscopy", "titration", "lab safety", "data analysis",
        "scientific writing", "quality control", "GC-MS", "Excel",
        "research methodology", "organic chemistry", "report writing",
        "regulatory compliance",
    ],
    "Biotechnologist": [
        "genetic engineering", "CRISPR", "PCR", "cell culture",
        "bioinformatics", "lab safety", "scientific writing",
        "fermentation", "protein purification", "microscopy",
        "data analysis", "biochemistry", "regulatory compliance",
    ],
    "Epidemiologist": [
        "biostatistics", "R", "SPSS", "SAS", "public health",
        "data analysis", "research methodology", "scientific writing",
        "epidemiological modelling", "survey design", "SPSS",
        "disease surveillance", "report writing", "literature review",
    ],
    "Neuroscientist": [
        "neuroscience", "MATLAB", "Python", "data analysis",
        "scientific writing", "fMRI", "EEG", "statistics",
        "experimental design", "research methodology",
        "literature review", "R", "lab techniques",
    ],
    "Geologist": [
        "GIS", "ArcGIS", "field mapping", "rock analysis",
        "data analysis", "scientific writing", "remote sensing",
        "geochemistry", "stratigraphy", "AutoCAD", "Excel",
        "report writing", "research methodology",
    ],
    "Bioinformatician": [
        "Python", "R", "Linux", "bioinformatics", "genomics",
        "sequence analysis", "BLAST", "data analysis", "machine learning",
        "scientific writing", "statistics", "databases", "Git",
    ],
    "Pharmacologist": [
        "drug development", "pharmacokinetics", "clinical trials",
        "lab safety", "data analysis", "scientific writing",
        "cell culture", "ELISA", "statistics", "Excel",
        "regulatory compliance", "research methodology", "biochemistry",
    ],
    "Marine Biologist": [
        "field sampling", "ecology", "data analysis", "scientific writing",
        "GIS", "SCUBA diving", "statistics", "R", "research methodology",
        "taxonomy", "environmental assessment", "report writing",
    ],
    "Agricultural Scientist": [
        "soil science", "crop science", "data analysis", "GIS",
        "field research", "scientific writing", "statistics", "R",
        "agronomy", "pest management", "irrigation", "report writing",
    ],
    "Food Scientist": [
        "food chemistry", "quality control", "HACCP", "lab safety",
        "sensory evaluation", "data analysis", "regulatory compliance",
        "food microbiology", "Excel", "scientific writing", "nutrition",
        "product development", "HPLC",
    ],
    "Materials Scientist": [
        "materials characterisation", "SEM", "XRD", "MATLAB",
        "data analysis", "scientific writing", "lab safety",
        "polymer science", "nanotechnology", "research methodology",
        "experimental design", "AutoCAD", "Python",
    ],

    # ── Arts & Design ──────────────────────────────────────────────────────
    "Graphic Designer": [
        "Adobe Photoshop", "Adobe Illustrator", "InDesign", "typography",
        "color theory", "branding", "visual communication", "logo design",
        "print design", "digital design", "Figma", "creativity",
        "layout design",
    ],
    "UX Designer": [
        "Figma", "user research", "wireframing", "prototyping",
        "usability testing", "Adobe XD", "information architecture",
        "user personas", "interaction design", "accessibility",
        "design thinking", "visual design", "HTML",
    ],
    "Content Creator": [
        "video editing", "Adobe Premiere", "storytelling", "social media",
        "SEO", "content strategy", "copywriting", "photography",
        "YouTube", "Instagram", "Final Cut Pro", "scriptwriting",
        "audience engagement",
    ],
    "Video Editor": [
        "Adobe Premiere", "Final Cut Pro", "After Effects", "video editing",
        "color grading", "audio editing", "motion graphics", "storytelling",
        "DaVinci Resolve", "scriptwriting", "Adobe Photoshop",
        "YouTube", "project management",
    ],
    "Animator": [
        "Adobe Animate", "After Effects", "Blender", "3D modeling",
        "rigging", "motion graphics", "storyboarding", "Adobe Photoshop",
        "Illustrator", "visual storytelling", "Maya", "character design",
        "compositing",
    ],
    "Fashion Designer": [
        "sketching", "Adobe Illustrator", "pattern making", "garment construction",
        "fashion illustration", "trend analysis", "textile knowledge",
        "Adobe Photoshop", "draping", "sewing", "CLO 3D",
        "branding", "portfolio development",
    ],
    "Interior Designer": [
        "AutoCAD", "SketchUp", "3D rendering", "space planning",
        "color theory", "Adobe Photoshop", "Revit", "material selection",
        "client communication", "project management", "sketching",
        "lighting design", "furniture design",
    ],
    "Photographer": [
        "photography", "Adobe Lightroom", "Adobe Photoshop", "photo editing",
        "composition", "lighting", "color grading", "portrait photography",
        "commercial photography", "Capture One", "storytelling",
        "social media", "client communication",
    ],
    "Illustrator": [
        "Adobe Illustrator", "Adobe Photoshop", "Procreate", "drawing",
        "character design", "digital painting", "composition", "color theory",
        "typography", "storyboarding", "visual storytelling",
        "InDesign", "creativity",
    ],
    "Music Producer": [
        "DAW", "Ableton Live", "FL Studio", "mixing", "mastering",
        "music theory", "sound design", "recording", "Logic Pro",
        "MIDI", "arrangement", "audio engineering", "music composition",
    ],
    "Art Director": [
        "Adobe Photoshop", "Adobe Illustrator", "visual communication",
        "branding", "typography", "team leadership", "creative direction",
        "project management", "InDesign", "Figma", "color theory",
        "client communication", "campaign management",
    ],
    "Game Designer": [
        "game design", "Unity", "Unreal Engine", "level design",
        "storytelling", "prototyping", "player experience", "C#",
        "3D modeling", "storyboarding", "Adobe Photoshop",
        "user testing", "documentation",
    ],
    "Product Designer": [
        "Figma", "user research", "prototyping", "design thinking",
        "wireframing", "visual design", "usability testing",
        "Adobe XD", "interaction design", "accessibility",
        "product strategy", "stakeholder communication", "Sketch",
    ],
    "Brand Strategist": [
        "branding", "market research", "copywriting", "visual communication",
        "Adobe Illustrator", "content strategy", "social media marketing",
        "typography", "color theory", "campaign management",
        "analytics", "stakeholder communication", "Adobe Photoshop",
    ],
    "Film Director": [
        "scriptwriting", "storyboarding", "cinematography", "directing",
        "Adobe Premiere", "Final Cut Pro", "storytelling", "production management",
        "casting", "lighting", "sound design", "editing", "communication",
    ],

    # ── Humanities & Social Sciences ───────────────────────────────────────
    "Content Writer": [
        "SEO", "copywriting", "content strategy", "research", "editing",
        "WordPress", "social media", "blogging", "storytelling",
        "grammar", "journalism", "proofreading", "keyword research",
    ],
    "HR Manager": [
        "recruitment", "talent acquisition", "employee relations",
        "payroll", "performance management", "HRIS", "labor law",
        "onboarding", "training and development", "conflict resolution",
        "communication", "Excel", "policy writing",
    ],
    "Marketing Specialist": [
        "SEO", "Google Ads", "social media marketing", "content marketing",
        "email marketing", "analytics", "market research", "branding",
        "copywriting", "campaign management", "Google Analytics",
        "CRM", "A/B testing",
    ],
    "Teacher / Educator": [
        "curriculum design", "lesson planning", "classroom management",
        "assessment", "communication", "pedagogy", "educational technology",
        "student engagement", "differentiated instruction", "LMS",
        "feedback", "public speaking", "report writing",
    ],
    "Psychologist": [
        "counseling", "psychotherapy", "psychological assessment",
        "CBT", "research methodology", "statistics", "report writing",
        "ethics", "mental health", "diagnostic skills", "SPSS",
        "empathy", "case management",
    ],
    "Journalist": [
        "investigative reporting", "news writing", "editing", "research",
        "interviewing", "SEO", "social media", "fact-checking",
        "content strategy", "AP Style", "video journalism",
        "photography", "storytelling",
    ],
    "Social Worker": [
        "case management", "counseling", "advocacy", "community outreach",
        "crisis intervention", "communication", "empathy",
        "report writing", "ethics", "policy knowledge",
        "conflict resolution", "mental health", "cultural competency",
    ],
    "Legal Researcher": [
        "legal research", "case analysis", "legal writing", "Westlaw",
        "LexisNexis", "contract review", "regulatory compliance",
        "critical thinking", "communication", "ethics",
        "citation", "report writing", "attention to detail",
    ],
    "Economist": [
        "econometrics", "R", "Python", "statistics", "data analysis",
        "economic modelling", "Excel", "research methodology",
        "policy analysis", "scientific writing", "STATA",
        "literature review", "forecasting",
    ],
    "Political Scientist": [
        "political analysis", "research methodology", "data analysis",
        "scientific writing", "policy analysis", "statistics", "R",
        "qualitative research", "literature review", "public speaking",
        "SPSS", "report writing", "critical thinking",
    ],
    "Event Planner": [
        "event management", "project management", "budgeting",
        "vendor negotiation", "communication", "marketing",
        "logistics", "social media", "problem solving",
        "client management", "Excel", "time management", "creativity",
    ],
    "Translator / Interpreter": [
        "translation", "bilingual proficiency", "cultural competency",
        "editing", "proofreading", "research", "CAT tools",
        "terminology management", "communication", "attention to detail",
        "subject matter expertise", "time management", "Microsoft Office",
    ],
    "Public Relations Specialist": [
        "media relations", "press release writing", "social media",
        "communication", "crisis management", "copywriting",
        "brand management", "event management", "research",
        "stakeholder communication", "SEO", "analytics", "CRM",
    ],
    "Urban Planner": [
        "GIS", "ArcGIS", "urban design", "data analysis", "AutoCAD",
        "zoning regulations", "environmental assessment", "report writing",
        "community engagement", "project management", "research methodology",
        "policy analysis", "statistics",
    ],
    "Policy Analyst": [
        "policy analysis", "research methodology", "data analysis",
        "report writing", "statistics", "R", "Excel", "STATA",
        "literature review", "stakeholder communication",
        "critical thinking", "econometrics", "public speaking",
    ],
    "Historian": [
        "historical research", "archival research", "scientific writing",
        "literature review", "critical thinking", "citation",
        "data analysis", "qualitative research", "public speaking",
        "editing", "research methodology", "teaching", "documentation",
    ],
    "Librarian": [
        "cataloguing", "information management", "database management",
        "research assistance", "digital archiving", "communication",
        "library management systems", "metadata", "SQL",
        "information literacy", "report writing", "customer service",
    ],
    "Nonprofit Manager": [
        "grant writing", "fundraising", "project management",
        "stakeholder communication", "budgeting", "community outreach",
        "advocacy", "volunteer management", "social media",
        "reporting", "leadership", "CRM", "event management",
    ],
}

# ── Title variants per role ────────────────────────────────────────────────
TITLE_VARIANTS = {
    "Data Scientist":           ["Data Scientist", "Senior Data Scientist", "Applied Data Scientist"],
    "ML Engineer":              ["Machine Learning Engineer", "ML Engineer", "AI Engineer"],
    "Data Analyst":             ["Data Analyst", "Business Data Analyst", "Analytics Engineer"],
    "Backend Developer":        ["Backend Developer", "Backend Engineer", "API Developer"],
    "Frontend Developer":       ["Frontend Developer", "Frontend Engineer", "UI Developer"],
    "DevOps Engineer":          ["DevOps Engineer", "Site Reliability Engineer", "Cloud Engineer"],
    "NLP Researcher":           ["NLP Researcher", "NLP Engineer", "Language AI Engineer"],
    "Cybersecurity Analyst":    ["Cybersecurity Analyst", "Security Analyst", "Information Security Analyst"],
    "Cloud Architect":          ["Cloud Architect", "Cloud Solutions Architect", "Cloud Engineer"],
    "Mobile App Developer":     ["Mobile App Developer", "Android Developer", "iOS Developer"],
    "Full Stack Developer":     ["Full Stack Developer", "Full Stack Engineer", "Software Engineer"],
    "Game Developer":           ["Game Developer", "Game Engineer", "Unity Developer"],
    "Software QA Engineer":     ["QA Engineer", "Software Tester", "Quality Assurance Engineer"],
    "Database Administrator":   ["Database Administrator", "DBA", "Database Engineer"],
    "IT Project Manager":       ["IT Project Manager", "Technical Project Manager", "Scrum Master"],
    "Blockchain Developer":     ["Blockchain Developer", "Smart Contract Developer", "Web3 Developer"],
    "Embedded Systems Engineer":["Embedded Engineer", "Firmware Engineer", "Embedded Systems Developer"],
    "AI Researcher":            ["AI Researcher", "Research Scientist - AI", "Deep Learning Researcher"],
    "Research Scientist":       ["Research Scientist", "Senior Researcher", "Research Associate"],
    "Environmental Scientist":  ["Environmental Scientist", "Environmental Consultant", "Ecologist"],
    "Biomedical Analyst":       ["Biomedical Analyst", "Lab Analyst", "Biomedical Scientist"],
    "Physics Researcher":       ["Physics Researcher", "Research Physicist", "Research Associate - Physics"],
    "Chemistry Analyst":        ["Chemistry Analyst", "Analytical Chemist", "QC Chemist"],
    "Biotechnologist":          ["Biotechnologist", "Biotech Researcher", "Bioprocess Engineer"],
    "Epidemiologist":           ["Epidemiologist", "Public Health Researcher", "Disease Surveillance Officer"],
    "Neuroscientist":           ["Neuroscientist", "Research Neuroscientist", "Cognitive Scientist"],
    "Geologist":                ["Geologist", "Engineering Geologist", "Hydrogeologist"],
    "Bioinformatician":         ["Bioinformatician", "Computational Biologist", "Genomics Data Analyst"],
    "Pharmacologist":           ["Pharmacologist", "Research Pharmacologist", "Clinical Pharmacologist"],
    "Marine Biologist":         ["Marine Biologist", "Marine Ecologist", "Oceanographer"],
    "Agricultural Scientist":   ["Agricultural Scientist", "Agronomist", "Crop Scientist"],
    "Food Scientist":           ["Food Scientist", "Food Technologist", "R&D Food Scientist"],
    "Materials Scientist":      ["Materials Scientist", "Materials Engineer", "Research Scientist - Materials"],
    "Graphic Designer":         ["Graphic Designer", "Visual Designer", "Senior Graphic Designer"],
    "UX Designer":              ["UX Designer", "UI/UX Designer", "Product Designer"],
    "Content Creator":          ["Content Creator", "Digital Creator", "Social Media Creator"],
    "Video Editor":             ["Video Editor", "Film Editor", "Post-Production Editor"],
    "Animator":                 ["Animator", "Motion Graphics Artist", "3D Animator"],
    "Fashion Designer":         ["Fashion Designer", "Apparel Designer", "Textile Designer"],
    "Interior Designer":        ["Interior Designer", "Interior Decorator", "Space Designer"],
    "Photographer":             ["Photographer", "Commercial Photographer", "Photojournalist"],
    "Illustrator":              ["Illustrator", "Digital Artist", "Concept Artist"],
    "Music Producer":           ["Music Producer", "Audio Engineer", "Sound Designer"],
    "Art Director":             ["Art Director", "Creative Director", "Senior Art Director"],
    "Game Designer":            ["Game Designer", "Level Designer", "Gameplay Designer"],
    "Product Designer":         ["Product Designer", "UX Product Designer", "Senior Product Designer"],
    "Brand Strategist":         ["Brand Strategist", "Brand Manager", "Brand Designer"],
    "Film Director":            ["Film Director", "Director", "Creative Director - Film"],
    "Content Writer":           ["Content Writer", "Copywriter", "SEO Writer"],
    "HR Manager":               ["HR Manager", "Human Resources Manager", "People Operations Manager"],
    "Marketing Specialist":     ["Marketing Specialist", "Digital Marketing Specialist", "Growth Marketer"],
    "Teacher / Educator":       ["Teacher", "Educator", "Instructor", "Lecturer"],
    "Psychologist":             ["Psychologist", "Clinical Psychologist", "Counseling Psychologist"],
    "Journalist":               ["Journalist", "Reporter", "News Writer", "Correspondent"],
    "Social Worker":            ["Social Worker", "Case Manager", "Community Worker"],
    "Legal Researcher":         ["Legal Researcher", "Paralegal", "Legal Analyst"],
    "Economist":                ["Economist", "Economic Analyst", "Research Economist"],
    "Political Scientist":      ["Political Scientist", "Policy Researcher", "Political Analyst"],
    "Event Planner":            ["Event Planner", "Event Coordinator", "Event Manager"],
    "Translator / Interpreter": ["Translator", "Interpreter", "Language Specialist"],
    "Public Relations Specialist": ["PR Specialist", "Public Relations Officer", "Communications Specialist"],
    "Urban Planner":            ["Urban Planner", "City Planner", "Regional Planner"],
    "Policy Analyst":           ["Policy Analyst", "Policy Advisor", "Research Analyst"],
    "Historian":                ["Historian", "Research Historian", "Archivist"],
    "Librarian":                ["Librarian", "Information Specialist", "Library Manager"],
    "Nonprofit Manager":        ["Nonprofit Manager", "NGO Program Manager", "Executive Director"],
}

DESCRIPTION_TEMPLATES = {
    r: "{title} role requiring {s0}, {s1}, {s2}. Experience with {s3}, {s4}, {s5} valued."
    for r in CANONICAL_ROLES
}


def generate_corpus(n_per_role: int = 5) -> pd.DataFrame:
    records = []
    for role in CANONICAL_ROLES:
        pool   = ROLE_SKILLS[role]
        titles = TITLE_VARIANTS[role]
        tmpl   = DESCRIPTION_TEMPLATES[role]
        for _ in range(n_per_role):
            sampled = random.sample(pool, min(6, len(pool)))
            title   = random.choice(titles)
            desc    = tmpl.format(title=title, s0=sampled[0], s1=sampled[1],
                                   s2=sampled[2], s3=sampled[3], s4=sampled[4], s5=sampled[5])
            records.append({"title": title, "canonical_role": role,
                             "description": desc, "true_skills": sampled})
    return pd.DataFrame(records).sample(frac=1, random_state=42).reset_index(drop=True)


ESCO_SKILLS = sorted({skill for skills in ROLE_SKILLS.values() for skill in skills})
