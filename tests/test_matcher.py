from matcher.skill_matcher import match_skills

def test_match_skills_basic():
    user = ["python", "sql"]
    job = ["python", "java"]

    score, matched = match_skills(user, job)

    assert score == 0.5
    assert "python" in matched

def test_match_skills_no_overlap():
    user = ["html"]
    job = ["python", "java"]

    score, matched = match_skills(user, job)

    assert score == 0
    assert matched == []