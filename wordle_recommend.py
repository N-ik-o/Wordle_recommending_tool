import random

#create wordlists
with open("/Users/niko1/Documents/Python/games/wordle_words/possible_words.txt", "r") as f:
    lines = f.readlines()
    lines = [line.strip().upper() for line in lines]

#check and recommend
def recommend(guess, check, wrong_letters, wrong_positions, correct_letters, fixed_letters, possible_recommendations):
    new_recommendations = set()
    for letter in range(5):
        if check[letter] == "-" and guess[letter] not in correct_letters:
            wrong_letters.add(guess[letter])
        elif check[letter] == ".":
            correct_letters.add(guess[letter])
            wrong_positions[letter] = guess[letter]
        elif check[letter] == "_":
            fixed_letters[letter] = guess[letter]
    print(f"wrong: {wrong_letters} correct: {correct_letters} fixed: {fixed_letters}")
    for possible in possible_recommendations:
        valid = True
        for i, letter in fixed_letters.items():
            if possible[i] != letter:
                valid = False
                break
        for i, letter in wrong_positions.items():
            if possible[i] == letter:
                valid = False
                break
        for correct in correct_letters:
            if correct not in possible:
                valid = False
                break
        for i in range(5):
            if possible[i] in wrong_letters and possible[i] not in fixed_letters.values():
                valid = False
                break
        if valid:
            new_recommendations.add(possible)
    possible_recommendations = new_recommendations
    print(f"There are {len(possible_recommendations)} possible words left")
    if len(possible_recommendations) >= 10:
        print(f"Try {random.sample(list(possible_recommendations),10)}")
    elif len(possible_recommendations) >= 1:
        print(f"Try {random.sample(list(possible_recommendations),len(possible_recommendations))}")
    else:
        print("Something went wrong, there are no more valid words")
    return wrong_letters, wrong_positions, correct_letters, fixed_letters, possible_recommendations
    

def get_recommendation():
    print("\n\n---------------------------\nLet's play wordle together!\n---------------------------\n")
    possible_recommendations = lines
    wrong_letters = set()
    wrong_positions = {}
    correct_letters = set()
    fixed_letters = {}
    again = ""
    while again != "y":
        guess = input("\n\nWhat word did u enter? ").upper()
        check = input("How was it checked? \n('-': wrong letter, '.': correct letter, wrong place, '_': correct letter and place)\n")
        wrong_letters,wrong_positions,correct_letters,fixed_letters,possible_recommendations = recommend(guess,check,wrong_letters,wrong_positions,correct_letters,fixed_letters,possible_recommendations)
        again = input("Was it correct? (y/n)")
    print("Congrats!")

get_recommendation()