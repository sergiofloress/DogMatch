# DogMatch

#### Video Demo:
<ADD YOUR VIDEO URL HERE>

#### Description:

DogMatch is a command-line program that recommends dog breeds based on a person's lifestyle, home environment, experience, preferences, family situation, and budget.

I chose this project because I wanted to build something practical with the Python concepts I learned in CS50P. I also wanted a project where the result depended on several different inputs instead of just giving the same answer every time.

DogMatch asks the user a questionnaire and compares the answers with information from 20 different dog breeds. Each breed receives a compatibility score, and at the end the program displays the five breeds with the highest scores.

The final result includes a score out of 100, an estimated monthly cost, some of the strongest parts of the match, and a possible area that the user should consider before choosing that breed.

For example, a breed can fit someone's home, exercise availability, and budget very well, but still lose some points if the user wants a medium-sized dog and the breed is small.

## How the program works

When the program starts, it loads the dog breed information stored in `breeds.json`.

The user then answers 15 questions related to:

- Type of home
- Yard size
- Climate
- Daily exercise availability
- Activity level
- Time the dog will spend alone
- Training time
- Children in the home
- Other dogs
- Cats or small pets
- Previous dog experience
- Preferred dog size
- Shedding tolerance
- Barking tolerance
- Monthly budget

The answers are stored in a dictionary.

After the questionnaire is completed, DogMatch goes through every breed in the JSON file and calculates different compatibility scores.

The complete match score is worth 100 points:

- Exercise: 20 points
- Housing and yard: 15 points
- Time alone: 15 points
- Climate: 10 points
- Budget: 10 points
- Owner experience: 10 points
- Family and other pets: 10 points
- Shedding: 5 points
- Barking: 3 points
- Size preference: 2 points

I decided to give different categories different weights because I did not think every preference should have the same importance.

For example, being able to provide enough exercise or having an appropriate living environment has a much bigger effect on whether a dog fits someone's lifestyle than simply preferring one size over another.

After all 20 breeds have been evaluated, the program sorts the results from highest to lowest score and displays the Top 5.

## Monthly cost estimate

DogMatch also calculates an estimated monthly cost for every breed.

The monthly cost is not meant to represent the exact amount that somebody will spend on a dog. It is only an estimate that helps compare breeds.

The estimate currently uses two main factors:

- Approximate adult weight
- Grooming requirements

The program uses the average of the minimum and maximum breed weight to estimate food costs.

Smaller dogs receive a lower estimated food cost, while larger dogs receive a higher one.

Grooming is also estimated using the grooming level stored in `breeds.json`.

The estimated food and grooming costs are then added together.

I decided to calculate the monthly cost instead of storing a fixed cost for every breed because costs are not exactly the same for every individual dog and they can also change over time.

The values used in this project are in U.S. dollars.

The estimate does not include every possible expense related to owning a dog.

## Match explanations

At first, DogMatch only displayed the final numerical score for each breed.

I later decided that a score by itself was not very useful because it did not explain why one breed ranked higher than another.

For that reason, the final version also looks at the individual category scores.

For every breed in the Top 5, DogMatch shows three areas where the breed matches the user particularly well.

It can also show a "Watch out for" category when one part of the match is noticeably weaker.

An example output can look like this:

1. Maltese - 98/100 - Estimated monthly cost: $70  
   Strong matches: exercise availability, living situation, time spent alone  
   Watch out for: preferred dog size

The program calculates these explanations by comparing each category score with the maximum possible score for that category.

This is important because the categories have different maximum values. For example, Exercise is worth 20 points while Size is only worth 2.

The program converts them into relative percentages before deciding which areas are strongest or weakest.

## Project files

### `project.py`

This is the main Python file and contains most of the program logic.

It includes:

- `main()`
- Loading the JSON data
- The questionnaire
- Input validation
- Monthly cost estimation
- All compatibility scoring functions
- Total score calculation
- Ranking the breeds
- Generating match explanations
- Displaying the Top 5 results

Instead of putting all of the matching logic inside `main()`, I separated the different scoring categories into their own functions.

Some of the functions include:

- `calculate_exercise_score()`
- `calculate_housing_score()`
- `calculate_alone_score()`
- `calculate_climate_score()`
- `calculate_budget_score()`
- `calculate_experience_score()`
- `calculate_family_score()`
- `calculate_shedding_score()`
- `calculate_barking_score()`
- `calculate_size_score()`
- `generate_match_reasons()`

Separating these functions made the project easier to debug while I was building it.

It also made it possible to test specific parts of the matching system without having to complete the full questionnaire every time.

### `breeds.json`

This file contains the information used by DogMatch for the 20 breeds.

Each breed has information such as:

- Name
- Size
- Exercise requirements
- Energy level
- Mental stimulation
- Apartment suitability
- Yard requirements
- Time-alone tolerance
- Experience required
- Trainability
- Compatibility with children
- Compatibility with other dogs
- Compatibility with cats and small pets
- Shedding
- Barking
- Grooming requirements
- Climate compatibility
- Weight
- Lifespan

Several characteristics use a scale from 1 to 5.

The scale makes it easier for the program to compare breeds using the same type of values.

The breed information was compiled using general breed information from sources such as the American Kennel Club, along with general pet-care references such as the ASPCA.

The values from 1 to 5 are normalized values created for this project. They should not be interpreted as official or scientific ratings.

### `test_project.py`

This file contains the automated tests for DogMatch using pytest.

The current tests cover four important parts of the project:

- Budget scoring
- Size scoring
- Exercise scoring
- Match reason generation

One of the useful things about adding tests was being able to include cases that had already caused problems while developing the program.

For example, the breed dataset does not only contain `small`, `medium`, and `large`.

There are also intermediate sizes such as:

- `small_medium`
- `medium_large`

These values originally caused a `KeyError` in the size scoring function.

The tests now include those cases so that I can make sure the problem does not come back if the function is changed later.

### `requirements.txt`

This file contains the external Python packages needed for the project.

Most of DogMatch uses the Python standard library.

The main external package used is pytest for automated testing.

## Testing

The automated tests can be run with:

```bash
pytest test_project.py
```

On Windows, I normally use:

```bash
py -m pytest test_project.py
```

The current version has four test functions.

At the time of writing, all four tests pass.

The tests are useful because they allow me to check important parts of the scoring system without going through all 15 questionnaire questions manually.

## Running DogMatch

First, install the packages from `requirements.txt`:

```bash
pip install -r requirements.txt
```

Then run the program:

```bash
python project.py
```

On Windows, I normally use:

```bash
py project.py
```

DogMatch will load the breed data and begin asking the questionnaire questions.

After the final question, it evaluates all breeds and displays the five highest-scoring matches.

## Design decisions

One of the biggest parts of this project was deciding how the scoring system should work.

I did not want the program to automatically eliminate a breed every time one characteristic was not ideal.

Instead, most categories reduce the score depending on how far the breed is from the user's preference.

This means the final recommendations show trade-offs.

A dog does not need to be perfect in every category to appear in the Top 5.

Exercise is one example.

If the user cannot provide the minimum exercise required by a breed, the breed receives 0 exercise points.

If the user can provide exactly the minimum amount, the breed receives 15 out of 20 points.

Between the minimum and ideal exercise amount, the score increases gradually until reaching 20 points.

I used a similar idea in other parts of the project, although the exact rules depend on the category.

Another decision was to keep DogMatch as a command-line program.

I considered eventually making a graphical or web version, but for this version I wanted to concentrate on Python itself.

The project gave me practice with dictionaries, lists, JSON files, loops, functions, input validation, calculations, sorting, testing, and debugging.

Another design decision was to keep the breed dataset relatively small.

Twenty breeds were enough to create meaningful differences in the results while still allowing me to manually review and test the data.

Adding hundreds of breeds would be possible in the future because the information is stored separately in the JSON file.

## Limitations

DogMatch is a recommendation tool and not a guarantee that a specific breed will be appropriate for every person.

Individual dogs can behave very differently even when they are the same breed.

Their personality can also be affected by training, socialization, health, age, previous experiences, and other factors that are outside the scope of this project.

The monthly cost is also only an estimate.

It does not currently include costs such as:

- Emergency veterinary care
- Pet insurance
- Training classes
- Boarding
- Medication
- Toys and accessories
- Unexpected medical expenses

The current version is also limited to the 20 breeds included in `breeds.json`.

Mixed-breed dogs are not currently included.

In the future, I would like to expand the dataset, add mixed-breed profiles, improve the monthly cost model, and possibly create a graphical or web version of DogMatch.