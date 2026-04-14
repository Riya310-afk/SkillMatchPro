SKILLS = [
    "python", "java", "sql", "machine learning",
    "data analysis", "javascript", "html", "css",
    "react", "node", "django", "flask"
]

def extract_skills(text):
    text = text.lower()
    return [skill for skill in SKILLS if skill in text]
