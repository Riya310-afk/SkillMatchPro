import matplotlib.pyplot as plt
from collections import Counter

def generate_skill_chart(all_skills):
    skill_counts = Counter(all_skills)

    skills = list(skill_counts.keys())
    counts = list(skill_counts.values())

    plt.figure()
    plt.bar(skills, counts)
    plt.tight_layout()

    path = "static/skills_chart.png"
    plt.savefig(path)
    plt.close()
    return path