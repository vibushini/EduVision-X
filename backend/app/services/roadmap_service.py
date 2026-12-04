def generate_roadmap(role):

    roadmap = {

        "Python Developer": [
            "Python Fundamentals",
            "Object-Oriented Programming",
            "Data Structures & Algorithms",
            "SQL & Databases",
            "FastAPI",
            "REST API Development",
            "Git & GitHub",
            "Docker",
            "Testing with Pytest",
            "Authentication (JWT/OAuth)",
            "Cloud Deployment",
            "Build Real-world Projects",
            "Interview Preparation"
        ],

        "Machine Learning Engineer": [
            "Python",
            "NumPy",
            "Pandas",
            "Data Visualization",
            "Statistics",
            "Machine Learning",
            "Scikit-Learn",
            "Deep Learning",
            "TensorFlow",
            "PyTorch",
            "MLOps",
            "Deploy ML Models",
            "ML Projects"
        ],

        "AI Engineer": [
            "Python",
            "Machine Learning",
            "Deep Learning",
            "Natural Language Processing",
            "Transformers",
            "Large Language Models",
            "Prompt Engineering",
            "LangChain",
            "Vector Databases",
            "RAG",
            "AI Agents",
            "Deploy AI Applications"
        ],

        "Backend Developer": [
            "Python",
            "FastAPI",
            "REST APIs",
            "SQL",
            "PostgreSQL",
            "Redis",
            "Authentication",
            "Docker",
            "CI/CD",
            "AWS",
            "Deployment",
            "Backend Projects"
        ],

        "Data Analyst": [
            "Excel",
            "SQL",
            "Python",
            "Pandas",
            "NumPy",
            "Statistics",
            "Power BI",
            "Tableau",
            "Data Cleaning",
            "Data Visualization",
            "Business Analytics",
            "Portfolio Projects"
        ],

        "Full Stack Developer": [
            "HTML",
            "CSS",
            "JavaScript",
            "React",
            "TypeScript",
            "Node.js",
            "Express",
            "SQL",
            "MongoDB",
            "REST APIs",
            "Git",
            "Deployment"
        ],

        "Frontend Developer": [
            "HTML",
            "CSS",
            "JavaScript",
            "React",
            "TypeScript",
            "Tailwind CSS",
            "Redux",
            "API Integration",
            "Responsive Design",
            "Testing",
            "Deployment"
        ],

        "DevOps Engineer": [
            "Linux",
            "Networking",
            "Git",
            "Docker",
            "Kubernetes",
            "Jenkins",
            "CI/CD",
            "AWS",
            "Terraform",
            "Monitoring",
            "Cloud Security"
        ]
    }

    return roadmap.get(
        role,
        [
            "Programming Basics",
            "Python",
            "Git",
            "SQL",
            "Projects",
            "Interview Preparation"
        ]
    )