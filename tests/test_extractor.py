from nlp.skill_extractor import extract_skills

def test_extract_single_skill():
    text = "Looking for a Python developer"
    result = extract_skills(text)

    assert "python" in result

def test_extract_multiple_skills():
    text = "Required skills: Python, SQL, Java"
    result = extract_skills(text)

    assert "python" in result
    assert "sql" in result
    assert "java" in result