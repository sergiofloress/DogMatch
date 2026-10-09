import json

def main():
    breeds = load_breeds()
    print(f"DogMatch loaded {len(breeds)} breeds.")
    
    answers = ask_questions()
    
    results = []
    
    for breed in breeds:
        exercise_score = calculate_exercise_score(
        answers["exercise"],
        breed
    )
        housing_score = calculate_housing_score(
        answers["home"],
        answers["yard"],
        breed
    )
        alone_score = calculate_alone_score(
        answers["alone_time"],
        breed
    )
        climate_score = calculate_climate_score(
        answers["climate"],
        breed
    )
        monthly_cost = estimate_monthly_cost(breed)
    
        budget_score = calculate_budget_score(
        answers["monthly_budget"],
        monthly_cost
    )
        experience_score = calculate_experience_score(
    answers["experience"],
    breed
    )
        
        family_score = calculate_family_score(
            answers["children"],
            answers["other_dogs"],
            answers["cats_small_pets"],
            breed
    )
        
        shedding_score = calculate_shedding_score(
            answers["shedding_tolerance"],
            breed
    )
        
        barking_score = calculate_barking_score(
            answers["barking_tolerance"],
            breed
    )
        
        size_score = calculate_size_score(
            answers["size_preference"],
            breed
    )
        
        total_score = (
    exercise_score
    + housing_score
    + alone_score
    + climate_score
    + budget_score
    + experience_score
    + family_score
    + shedding_score
    + barking_score
    + size_score
)

        results.append({
    "breed": breed,
    "score": total_score,
    "monthly_cost": monthly_cost,
    "scores": {
        "exercise": exercise_score,
        "housing": housing_score,
        "alone": alone_score,
        "climate": climate_score,
        "budget": budget_score,
        "experience": experience_score,
        "family": family_score,
        "shedding": shedding_score,
        "barking": barking_score,
        "size": size_score
    }
})
    
    results.sort(
    key=lambda result: result["score"],
    reverse=True
)
    top_five = results[:5]
    
    print("\nTOP 5 DOG MATCHES")

    for index, result in enumerate(top_five, start=1):
        strengths, watch_out = generate_match_reasons(result["scores"])
        print(
        f"{index}. {result['breed']['name']} - "
        f"{result['score']:g}/100 - "
        f"Estimated monthly cost: ${result['monthly_cost']}"
    )
        print("   Strong matches: " + ", ".join(strengths))

        if watch_out:
            print("   Watch out for: " + watch_out)
        else:
            print("   No major trade-offs based on your preferences.")
        
def generate_match_reasons(scores):
    maximum_scores = {
        "exercise": 20,
        "housing": 15,
        "alone": 15,
        "climate": 10,
        "budget": 10,
        "experience": 10,
        "family": 10,
        "shedding": 5,
        "barking": 3,
        "size": 2
    }

    labels = {
        "exercise": "exercise availability",
        "housing": "living situation",
        "alone": "time spent alone",
        "climate": "climate",
        "budget": "monthly budget",
        "experience": "dog experience",
        "family": "family and pets",
        "shedding": "shedding preference",
        "barking": "barking tolerance",
        "size": "preferred dog size"
    }

    percentages = []

    for category, score in scores.items():
        percentage = score / maximum_scores[category]
        percentages.append((category, percentage))

    percentages.sort(
        key=lambda item: item[1],
        reverse=True
    )

    strengths = [
        labels[category]
        for category, percentage in percentages[:3]
    ]

    weakest_category, weakest_percentage = percentages[-1]

    if weakest_percentage < 0.8:
        watch_out = labels[weakest_category]
    else:
        watch_out = None

    return strengths, watch_out
    
def load_breeds():
    with open("breeds.json") as file:
        data = json.load(file)

    return data["breeds"]

def get_valid_option(question, options):
    while True:
        choice = input(question)

        if choice in options:
            return options[choice]

        print("Please choose a valid option.")

def calculate_exercise_score(user_exercise, breed):
    minimum = breed["exercise"]["min_minutes"]
    ideal = breed["exercise"]["ideal_minutes"]

    if user_exercise < minimum:
        return 0

    if user_exercise >= ideal:
        return 20

    total_range = ideal - minimum
    user_progress = user_exercise - minimum

    progress = user_progress / total_range
    extra_points = 5 * progress

    result = 15 + extra_points
    return result

def calculate_housing_score(user_home, user_yard, breed):
    apartment_suitability = breed["apartment_suitability"]
    yard_need = breed["yard_need"]
    
    required_suitability = {
    "apartment": 5,
    "small_house": 4,
    "house_with_yard": 2,
    "large_property": 1
} 
    home_requirement = required_suitability[user_home]
    home_difference = home_requirement - apartment_suitability
    
    if home_difference <= 0:
        home_score = 8
    elif home_difference == 1:
        home_score = 6
    elif home_difference == 2:
        home_score = 3
    else:
        home_score = 0
    
    yard_levels = {
        "no": 1,
        "small": 3,
        "medium_large": 5,
}
    yard_level = yard_levels[user_yard]
    yard_difference = yard_need - yard_level
    
    if yard_difference <= 0:
        yard_score = 7
    elif yard_difference == 1:
        yard_score = 5
    elif yard_difference == 2:
        yard_score = 2
    else:
        yard_score = 0
    
    housing_score = home_score + yard_score
    return housing_score

def calculate_alone_score(user_alone_time, breed):
    alone_tolerance = breed["alone_tolerance"]
    
    alone_levels = {
        "0_2": 1,
        "3_5": 2,
        "6_8": 4,
        "8_plus": 5
    }
    alone_level = alone_levels[user_alone_time]
    alone_difference = alone_level - alone_tolerance
    
    if alone_difference <= 0:
            alone_score = 15
    elif alone_difference == 1:
            alone_score = 10
    elif alone_difference == 2:
            alone_score = 5
    else:
            alone_score = 0
    return alone_score

def calculate_climate_score(user_climate, breed):
    climate = breed["climate"]
#Obtener suitability
    if user_climate == "variable":
        climate_suitability = (
        climate["hot"]
        + climate["warm_mild"]
        + climate["cool"]
        + climate["cold"]
    ) / 4
    else:
        climate_suitability = climate[user_climate]
#Convertir suitability en puntos
    if climate_suitability >= 4.5:
            climate_score = 10
    elif climate_suitability >= 3.5:
            climate_score = 8
    elif climate_suitability >= 2.5:
            climate_score = 6
    elif climate_suitability >= 1.5:
            climate_score = 3
    else:
            climate_score = 1
    return climate_score

def estimate_monthly_cost(breed):
    weight = breed["weight_lb"]

    min_weight = weight["min"]
    max_weight = weight["max"]

    average_weight = (min_weight + max_weight) / 2   

    if average_weight <= 20:
        food_cost = 30
    elif average_weight <= 40:
        food_cost = 40
    elif average_weight <= 70:
        food_cost = 55
    else:
        food_cost = 70

    grooming_level = breed["grooming"]

    grooming_costs = {
     1: 5,
     2: 10,
     3: 20,
     4: 30,
     5: 40
    }

    grooming_cost = grooming_costs[grooming_level]
    monthly_cost = food_cost + grooming_cost
    return monthly_cost

def calculate_budget_score(user_budget, monthly_cost):

    budget_limits = {
        "under_100": 100,
        "100_150": 150,
        "150_250": 250
    }

    if user_budget == "250_plus":
        return 10
    else:
        budget_limit = budget_limits[user_budget]
        budget_margin = budget_limit - monthly_cost
        budget_margin_ratio = budget_margin / budget_limit

        if budget_margin <= 0:
            return 0
        elif budget_margin_ratio <= 0.10:
            return 3
        elif budget_margin_ratio <= 0.25:
            return 7
        else:
            return 10

def calculate_experience_score(user_experience, breed):
    experience_levels = {
        "first_time": 1,
        "some": 3,
        "experienced": 5
    }
    experience_level = experience_levels[user_experience]
    
    required_experience = breed["experience_required"]
    
    experience_difference = required_experience - experience_level
    if experience_difference <= 0:
        return 10
    elif experience_difference <= 1:
        return 7
    elif experience_difference <= 2:
        return 3
    else:
        return 0

def calculate_family_score(user_children, user_other_dogs, user_cats_small_pets, breed):
    children_compatibility = breed["family"]["children"]
    if user_children == "no":
        children_score = 4
        
    elif user_children == "older_children":
        if children_compatibility >= 4:
            children_score = 4
        elif children_compatibility == 3:
                children_score = 3
        else:
            children_score = 1
    
    elif user_children == "young_children":
        if children_compatibility >= 5:
            children_score = 4
        elif children_compatibility == 4:
            children_score = 3
        elif children_compatibility == 3:
            children_score = 1
        else:
            children_score = 0
    
    dogs_compatibility = breed["family"]["other_dogs"]
    if user_other_dogs == "no":
        dogs_score = 3
        
    elif user_other_dogs == "yes":
        if dogs_compatibility >= 4:
            dogs_score = 3
        elif dogs_compatibility == 3:
            dogs_score = 2
        else:
            dogs_score = 0
    
    cats_compatibility = breed["family"]["cats_small_pets"]
    
    if user_cats_small_pets == "no":
        cats_score = 3
    
    elif user_cats_small_pets == "yes":
        if cats_compatibility >= 4:
            cats_score = 3
        elif cats_compatibility == 3:
                cats_score = 2
        else:
                cats_score = 0
    
    family_score = children_score + dogs_score + cats_score
    return family_score
    
def calculate_shedding_score(user_shedding, breed):
    shedding_level = breed["shedding"]
    
    if user_shedding == "dont mind":
        return 5
    
    elif user_shedding == "moderate":
        if shedding_level <= 3:
            return 5
        if shedding_level == 4:
            return 3
        else:
            return 1
    
    elif user_shedding == "very_little":
        if shedding_level == 1:
            return 5
        if shedding_level == 2:
            return 4
        if shedding_level == 3:
            return 2
        else:
            return 0
    
def calculate_barking_score(user_barking, breed):
    barking_level = breed["barking"]

    if user_barking == "dont_mind":
        return 3

    elif user_barking == "moderate":
        if barking_level <= 3:
            return 3
        elif barking_level == 4:
            return 2
        else:
            return 1

    elif user_barking == "low":
        if barking_level == 2:
            return 3
        elif barking_level == 3:
            return 2
        elif barking_level == 4:
            return 1
        else:
            return 0
    
def calculate_size_score(user_size, breed):
    breed_size = breed["size"]

    if user_size == "no_preference":
        return 2

    size_levels = {
        "small": 1,
        "small_medium": 1.5,
        "medium": 2,
        "medium_large": 2.5,
        "large": 3
    }

    size_difference = abs(
        size_levels[user_size] - size_levels[breed_size]
    )

    if size_difference == 0:
        return 2
    elif size_difference <= 1:
        return 1
    else:
        return 0
    
def ask_questions():
    answers = {}
    
    # Question 1: Home
    print("\nHOME & ENVIRONMENT")
    print("1. Apartment")
    print("2. Small house")
    print("3. House with yard")
    print("4. Large property")
    
    home_options = {
    "1": "apartment",
    "2": "small_house",
    "3": "house_with_yard",
    "4": "large_property"
}
    
    answers["home"] = get_valid_option(
    "\nWhat type of home do you live in? ",
    home_options
)
        
    # Question 2: Yard
    print("\nHOME & ENVIRONMENT")
    print("1. No")
    print("2. Small")
    print("3. Medium or large")
    
    yard_options = {
    "1": "no",
    "2": "small",
    "3": "medium_large"
}
    
    answers["yard"] = get_valid_option(
    "\nDo you have a secure yard? ",
    yard_options
)
    
    # Question 3: Climate
    print("\nHOME & ENVIRONMENT")
    print("1. Hot — typically above 80°F (27°C)")
    print("2. Warm/Mild — typically 60–80°F (16–27°C)")
    print("3. Cool — typically 40–60°F (4–16°C)")
    print("4. Cold — typically below 40°F (4°C)")
    print("5. Variable — significant seasonal changes")
    
    climate_options = {
    "1": "hot",
    "2": "warm_mild",
    "3": "cool",
    "4": "cold",
    "5": "variable"
    }
        
    answers["climate"] = get_valid_option(
    "\nWhat climate will the dog live in most of the year? ",
    climate_options
)
# Question 4: Daily exercise
    print("\nLIFESTYLE")
    print("1. At least 30 minutes")
    print("2. At least 45 minutes")
    print("3. At least 60 minutes")
    print("4. At least 90 minutes")
    print("5. At least 120 minutes")
    
    exercise_options = {
    "1": 30,
    "2": 45,
    "3": 60,
    "4": 90,
    "5": 120
    }
        
    answers["exercise"] = get_valid_option(
    "\nHow much daily exercise can you consistently provide? ",
    exercise_options
)
    
# Question 5: Active lifestyle
    print("\nLIFESTYLE")
    print("1. Low")
    print("2. Moderate")
    print("3. Active")
    print("4. Very Active")
    
    activity_options = {
    "1": "low",
    "2": "moderate",
    "3": "active",
    "4": "very_active"
    }
        
    answers["activity"] = get_valid_option(
    "\nHow active is your lifestyle? ",
    activity_options
)
    
# Question 6: Alone time
    print("\nLIFESTYLE")
    print("1. 0–2 hours")
    print("2. 3–5 hours")
    print("3. 6–8 hours")
    print("4. More than 8 hours")
    
    alone_options = {
    "1": "0_2",
    "2": "3_5",
    "3": "6_8",
    "4": "8_plus"
    }
        
    answers["alone_time"] = get_valid_option(
    "\nHow many hours will the dog usually be alone? ",
    alone_options
)
    
# Question 7: Training time
    print("\nLIFESTYLE")
    print("1. Very little")
    print("2. Some")
    print("3. Regular")
    print("4. A lot")
    
    training_options = {
    "1": "very_little",
    "2": "some",
    "3": "regular",
    "4": "a_lot"
    }
    
    answers["training_time"] = get_valid_option(
    "\nHow much time can you dedicate to training? ",
    training_options
)
    
# Question 8: Children at Home
    print("\nFAMILY & PETS")
    print("1. No")
    print("2. Older children")
    print("3. Young children")
    
    children_options = {
    "1": "no",
    "2": "older_children",
    "3": "young_children"
    }
        
    answers["children"] = get_valid_option(
    "\nAre there children in the home? ",
    children_options
)
    
# Question 9: Other dogs
    print("\nFAMILY & PETS")
    print("1. No")
    print("2. Yes")
    
    dogs_options = {
    "1": "no",
    "2": "yes"
    }
    
    answers["other_dogs"] = get_valid_option(
    "\nDo you have other dogs? ",
    dogs_options
)
    
# Question 10: Small pets
    print("\nFAMILY & PETS")
    print("1. No")
    print("2. Yes")
    
    small_pets_options = {
    "1": "no",
    "2": "yes"
    }
    
    answers["cats_small_pets"] = get_valid_option(
    "\nDo you have cats or other small pets? ",
    small_pets_options
)
    
# Question 11: Dog experience
    print("\nEXPERIENCE & PREFERENCES")
    print("1. First-time owner")
    print("2. Some experience")
    print("3. Experienced")
    
    experience_options = {
    "1": "first_time",
    "2": "some",
    "3": "experienced"
    }
    
    answers["experience"] = get_valid_option(
    "\nWhat is your experience with dogs? ",
    experience_options
)
    
# Question 12: Size preference
    print("\nEXPERIENCE & PREFERENCES")
    print("1. Small")
    print("2. Medium")
    print("3. Large")
    print("4. No preference")
    
    size_options = {
    "1": "small",
    "2": "medium",
    "3": "large", 
    "4": "no_preference"
    }
    
    answers["size_preference"] = get_valid_option(
    "\nWhat size dog do you prefer? ",
    size_options
)
    
# Question 13: Shedding tolerance
    print("\nEXPERIENCE & PREFERENCES")
    print("1. Very little")
    print("2. Moderate")
    print("3. Don't mind")
    
    shedding_options = {
    "1": "very_little",
    "2": "moderate",
    "3": "dont_mind"
    }
    
    answers["shedding_tolerance"] = get_valid_option(
    "\nHow much shedding are you comfortable with? ",
    shedding_options
)
    
# Question 14: Barking tolerance
    print("\nEXPERIENCE & PREFERENCES")
    print("1. Low")
    print("2. Moderate")
    print("3. Don't mind")
    
    barking_options = {
    "1": "low",
    "2": "moderate",
    "3": "dont_mind"
    }
    
    answers["barking_tolerance"] = get_valid_option(
    "\nHow much barking are you comfortable with? ",
    barking_options
)
    
# Question 15: Monthly budget
    print("\nBUDGET")
    print("1. Under $100")
    print("2. $100–$150")
    print("3. $150–$250")
    print("4. $250+")
    
    budget_options = {
    "1": "under_100",
    "2": "100_150",
    "3": "150_250",
    "4": "250_plus"
    }
    
    answers["monthly_budget"] = get_valid_option(
    "\nWhat is your monthly budget for your dog? ",
    budget_options
)
    return answers
if __name__ == "__main__":
    main()