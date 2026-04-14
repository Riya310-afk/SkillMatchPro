def recommend_courses(skills):
    courses = {
        "python": "Python for Everybody - Coursera",
        "java": "Java Programming Masterclass - Udemy",
        "sql": "SQL for Data Science - Coursera",
        "machine learning": "Machine Learning - Coursera",
        "data analysis": "Data Analysis with Python - Coursera",
        "javascript": "JavaScript Basics - Udemy",
        "html": "HTML & CSS Bootcamp - Udemy",
        "css": "CSS Complete Guide - Udemy",
        "react": "React Developer Course - Udemy",
        "node": "Node.js Complete Guide - Udemy",
        "django": "Django for Beginners - Udemy",
        "flask": "Flask Web Development - Udemy"
    }

    recommendations = []

    for skill in skills:
        if skill in courses:
            recommendations.append(courses[skill])

    return list(set(recommendations))