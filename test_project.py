from project import (
    calculate_budget_score,
    calculate_size_score,
    calculate_exercise_score,
    generate_match_reasons,
)

def test_calculate_budget_score():
    assert calculate_budget_score("250_plus", 200) == 10
    assert calculate_budget_score("under_100", 100) == 0
    assert calculate_budget_score("under_100", 50) == 10
    
def test_calculate_size_score():
    assert calculate_size_score("medium", {"size": "medium"}) == 2
    assert calculate_size_score("medium", {"size": "small_medium"}) == 1
    assert calculate_size_score("medium", {"size": "medium_large"}) == 1
    assert calculate_size_score("small", {"size": "large"}) == 0
    assert calculate_size_score("no_preference", {"size": "large"}) == 2
    
def test_calculate_exercise_score():
    breed = {
        "exercise": {
            "min_minutes": 30,
            "ideal_minutes": 60
        }
    }

    assert calculate_exercise_score(20, breed) == 0
    assert calculate_exercise_score(30, breed) == 15
    assert calculate_exercise_score(45, breed) == 17.5
    assert calculate_exercise_score(60, breed) == 20
    assert calculate_exercise_score(90, breed) == 20
    
def test_generate_match_reasons():
    scores = {
        "exercise": 20,
        "housing": 9,
        "alone": 9,
        "climate": 6,
        "budget": 8,
        "experience": 6,
        "family": 9,
        "shedding": 3,
        "barking": 1,
        "size": 0
    }

    strengths, watch_out = generate_match_reasons(scores)

    assert strengths == [
        "exercise availability",
        "family and pets",
        "monthly budget"
    ]

    assert watch_out == "preferred dog size"