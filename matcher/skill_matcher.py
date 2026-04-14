def match_skills(user_skills, job_skills):
    match = set(user_skills) & set(job_skills)
    score = len(match) / len(job_skills) if job_skills else 0
    return score, list(match)