import random #Do not update or remove

def main():
    input_filename = "WorldCapitals.txt" #Do not update
    output_filename = "HighScores.txt" #Do not update
    username = "wyi459" #use your username
    print_banner(username)
    world_capitals_dict = get_world_capitals_dictionary(input_filename)
    new_score = run_quiz(world_capitals_dict)
    handle_high_scores(username, new_score, output_filename)
    #To complete

#To complete
def print_banner(username):
    name_length = len(username)
    length = len('#  World Capitals Quiz For   #') + name_length
    print("#" * length)
    print(f"#  World Capitals Quiz For {username.upper()}  #")
    print("#" * length)
    print()

#To complete
def get_world_capitals_dictionary(filename):
    open_file = open(filename, 'r')
    comment = open_file.read().split("\n")
    open_file.close()
    world_capitals_dict = {}
    for information in comment:
        country, city = information.split(":")
        world_capitals_dict[country] = city
    return world_capitals_dict

#To complete
def get_player_answer(target_country, cities):
    print(f"Choices available: {cities}")
    print()
    answer = input(f"What is the capital city of {target_country}?")
    while answer not in cities:
        print("You must choose from the city choices available!")
        answer = input(f"What is the capital city of {target_country}?")
    return answer

#To complete
def run_round(world_capitals_dict, countries_tested):
    country, cities = get_question_data(world_capitals_dict, countries_tested)
    target = world_capitals_dict[country]
    countries_tested.append(country)
    score = 3
    answer = get_player_answer(country, cities)
    while answer != target and score != 0:       
        cities.pop(cities.index(answer))
        if score == 1:
            print("Your answer is incorrect! Better luck next time!")
        else:
            print("Your answer is incorrect! Please try again!")
            answer = get_player_answer(country, cities)
        score -= 1
    if score != 0:
        print("Your answer is correct! Well done!")
        print()
    return score

#To complete
def run_quiz(world_capitals_dict):
    countries_tested = []
    total = 0
    round = 1
    while round < 7:
        print(f"Round {round}:")
        print()
        total += run_round(world_capitals_dict, countries_tested)
        round += 1
        print()
    print(f"You have scored {total} out of 18 for the World Capital's Quiz!")
    return total

#To complete
def read_high_scores(filename):
    open_file = open(filename, 'r')
    comment = open_file.read().strip().split("\n")
    open_file.close()
    high_scores = []
    for index in range(1, len(comment)):
        number, score = comment[index].split()
        high_scores.append(int(score))
    return high_scores

#To complete
def update_high_scores(filename, username, high_scores, new_score):
    low_score = high_scores[4]
    if int(new_score) > int(low_score):
        high_scores[4] = int(new_score)
    high_scores.sort(reverse = True)
    output_file = open(filename, 'w')
    output_file.write(f"High Scores for {username}\n")
    for index in range(len(high_scores)):
        output_file.write(f"{index + 1}. {high_scores[index]}\n")
    output_file.close()

#To complete
def handle_high_scores(username, new_score, filename):
    high_scores = read_high_scores(filename)
    update_high_scores(filename, username, high_scores, new_score)

#Do not update or remove
def get_question_data(world_capitals_dict, countries_tested):
    countries = list(world_capitals_dict.keys())
    target_country = countries[random.randrange(0, len(countries))]
    while target_country in countries_tested:
        target_country = countries[random.randrange(0, len(countries))]
    countries_tested.append(target_country)
    countries.remove(target_country)
    cities = [world_capitals_dict[target_country]]
    while len(cities) < 5:
        country = countries[random.randrange(0, len(countries))]
        countries.remove(country)
        cities.append(world_capitals_dict[country])
    random.shuffle(cities)
    return target_country, cities

#Do not update or remove   
main()
