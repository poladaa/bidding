# program_dictionary = {
#     "Bug": "An error in a program that prevents the program from running as expected.",
#     "Function": "A piece of code that  you can easily call over and over again",
# }
#
#
#
# program_dictionary["Loop"] = "The action of doing something over and over again"
# empty_dictionary = {}
#
# # program_dictionary = {}
# # print(program_dictionary)
#
# program_dictionary["Bug"] = "123"
#
# # print(program_dictionary["Bug"])
#
# for key in program_dictionary:
#     print(key)
#     print(program_dictionary[key])


# student_scores = {
#     'Harry': 88,
#     'Ron': 78,
#     'Hermione': 95,
#     'Draco': 75,
#     'Neville': 60
# }
#
# for key in student_scores:
#     print(key)
#     print(student_scores[key])
#     grades = student_scores[key]
#     if grades >= 91 and grades <= 100:
#         print('Outstanding')
#     elif grades >= 81 and grades <= 90:
#         print('Exceeds Expectations')
#     elif grades >= 71 and grades <= 80:
#         print('Acceptable')
#     else:
#         print('Fail')
#
# student_grades = grades
# print(student_grades)

# student_scores = {
#     'Harry': 88,
#     'Ron': 78,
#     'Hermione': 95,
#     'Draco': 75,
#     'Neville': 60
# }
#
#
# student_grades = {}
#
#
# for student in student_scores:
#
#     score = student_scores[student]
#     print(score)
#
#     if score >= 91:
#         student_grades[student] = 'Outstanding'
#     elif score >= 81:
#         student_grades[student] = 'Exceeds Expectations'
#     elif score >= 71:
#         student_grades[student] = 'Acceptable'
#     else:
#         student_grades[student] = 'Fail'
#
# print(student_grades)

# capitals = {
#     'France': 'Paris',
#     'Germany': 'Lille',
# }

# travel_log = {
#     'France': ['Paris', 'Lille'],
#     'Germany': ['Berlin', 'Stuttgart'],
# }

# print(travel_log['France'][1])
# print(travel_log['Germany'][0])

# nested_list = ['A',"B", ['C','D']]
#
# # print(nested_list[2][1])
#
# travel_log = {
#     'France': {
#         'num_times_visited': 8,
#         'cities_visited': ['Paris', 'Lille'],
#     },
#     'Germany': {
#         'num_times_visited': 5,
#         'cities_visited': ['Hamburg', 'Berlin'],
#     },
# }
#
# print(travel_log['Germany']['cities_visited'][1])



def find_winner(bidding_dictionary):
    winner = ""
    highest_bid = 0

    max(bidding_dictionary)
    for bidder in bidding_dictionary:
        bid_amount = bidding_dictionary[bidder]
        if bid_amount > highest_bid:
            highest_bid = bid_amount
            winner = bidder


    print(f"The winner is {winner} with a bid of ${highest_bid}")



bids = {}
continue_bidding = True
while continue_bidding:
    name = input("What is your name? ").lower()
    price = int(input("What is your bid? $"))
    bids[name] = price
    should_continue = input("Are there any other bidders? Type 'yes' or 'no'  \n").lower()

    if should_continue == 'no':
        continue_bidding = False
        find_winner(bids)
    elif should_continue == 'yes':
        print("\n" * 100)



