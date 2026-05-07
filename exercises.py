# Exercise 0: Example

def print_greeting():
    python_is_fun = True

    if python_is_fun:
        print("Python is fun!")


print_greeting()


# Exercise 1: Vowel or Consonant

def check_letter():
    letter = input("Enter a letter: ")

    if not letter.isalpha() or len(letter) != 1:
        print("Invalid input. Please enter one letter.")
    elif letter.lower() in "aeiou":
        print(f"The letter {letter} is a vowel.")
    else:
        print(f"The letter {letter} is a consonant.")


check_letter()


# Exercise 2: Old Enough to Vote?

def check_voting_eligibility():
    age_input = input("Please enter your age: ")

    if not age_input.isdigit():
        print("Invalid input. Please enter a number.")
        return

    age = int(age_input)
    voting_age = 18

    if age >= voting_age:
        print("You are eligible to vote.")
    else:
        print("You are not old enough to vote.")


check_voting_eligibility()


# Exercise 3: Calculate Dog Years

def calculate_dog_years():
    age_input = input("Input a dog's age: ")

    if not age_input.isdigit():
        print("Invalid input. Please enter a number.")
        return

    dog_age = int(age_input)

    if dog_age < 0:
        print("Invalid age.")
    elif dog_age <= 2:
        dog_years = dog_age * 10
        print(f"The dog's age in dog years is {dog_years}.")
    else:
        dog_years = 20 + ((dog_age - 2) * 7)
        print(f"The dog's age in dog years is {dog_years}.")


calculate_dog_years()


# Exercise 4: Weather Advice

def weather_advice():
    cold = input("Is it cold? (yes/no): ").lower()
    raining = input("Is it raining? (yes/no): ").lower()

    if cold == "yes" and raining == "yes":
        print("Wear a waterproof coat.")
    elif cold == "yes" and raining == "no":
        print("Wear a warm coat.")
    elif cold == "no" and raining == "yes":
        print("Carry an umbrella.")
    elif cold == "no" and raining == "no":
        print("Wear light clothing.")
    else:
        print("Invalid input. Please answer yes or no.")


weather_advice()


# Exercise 5: What's the Season?

def determine_season():
    month = input("Enter the month of the year (Jan - Dec): ")
    day_input = input("Enter the day of the month: ")

    month = month.capitalize()

    valid_months = [
        "Jan", "Feb", "Mar", "Apr", "May", "Jun",
        "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
    ]

    if month not in valid_months:
        print("Invalid month.")
        return

    if not day_input.isdigit():
        print("Invalid day.")
        return

    day = int(day_input)

    if day < 1 or day > 31:
        print("Invalid day.")
        return

    if month in ["Jan", "Feb"]:
        season = "Winter"
    elif month == "Mar":
        if day <= 19:
            season = "Winter"
        else:
            season = "Spring"
    elif month in ["Apr", "May"]:
        season = "Spring"
    elif month == "Jun":
        if day <= 20:
            season = "Spring"
        else:
            season = "Summer"
    elif month in ["Jul", "Aug"]:
        season = "Summer"
    elif month == "Sep":
        if day <= 21:
            season = "Summer"
        else:
            season = "Fall"
    elif month in ["Oct", "Nov"]:
        season = "Fall"
    elif month == "Dec":
        if day <= 20:
            season = "Fall"
        else:
            season = "Winter"

    print(f"{month} {day} is in {season}.")


determine_season()

# Exercise 6: Number Guessing Game

def guess_number():
    target_number = 42
    max_attempts = 5

    print("Guess a number between 1 and 100.")

    for attempt in range(1, max_attempts + 1):

        if attempt == 5:
            print("Last chance!")

        guess_input = input(f"Attempt {attempt}: Enter your guess: ")

        if not guess_input.isdigit():
            print("Invalid input. Please enter a number.")
            continue

        guess = int(guess_input)

        if guess < 1 or guess > 100:
            print("Please guess a number between 1 and 100.")
        elif guess == target_number:
            print("Congratulations, you guessed correctly!")
            return
        elif guess < target_number and not guess == target_number:
            print("Guess is too low.")
        elif guess > target_number or guess != target_number:
            print("Guess is too high.")

    print("Sorry, you failed to guess the number in five attempts.")


guess_number()