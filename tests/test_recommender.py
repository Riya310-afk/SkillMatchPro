from recommender.course_recommender import recommend_courses

def test_recommend_courses_basic():
    skills = ["python", "sql"]
    courses = recommend_courses(skills)

    assert len(courses) > 0

def test_recommend_courses_empty():
    skills = ["unknownskill"]
    courses = recommend_courses(skills)

    assert courses == []