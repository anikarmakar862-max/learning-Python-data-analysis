# quiz game
# #------------------------------------

def new_game():
    answers = []
    correct_answers = 0
    question_number= 1
    for key in questions:
        print("-------------------------------")
        print(key)

        for i in options[question_number - 1]:
            print(i)

        input_answer = input("Enter A, B, C  or D : ")
        input_answer = input_answer.upper()
        answers.append(input_answer)

        correct_answers += check_answers(questions.get(key),input_answer)
        question_number +=1

    display_score(correct_answers)
    play_again()

#----------------------------------------------------

def check_answers(keys,answers):
    if keys == answers:
        print("CORRECT!")
        return 1
    else:
        print("INCORRECT!")
        return 0


#----------------------------------------------------

def display_score(correct_answers):
    print("Congratulation You have scored: "+ str(correct_answers)+ "Points")
    accuracy = ((correct_answers/len(questions))*100)
    print("Your accuracy percentage is " + str(accuracy) + "%")

#----------------------------------------------------

def play_again():
    response = input("Do you want to Play Again?(yes/no): ")
    response = play_agian_input.lower()
    if response == "yes":
        return true
    else:
        return false
#----------------------------------------------------

questions = {
    "Who created python?: ": "A",
    "What year was python created?: ": "B",
    "Python is tributed to which comedy group?: ": "C",
    "Is the Earth round?: ": "A"
 }
options = [["A. Guido van Rossum","B. Elon Mask","C Bill Gates","D. Mark Zukarburg"],
            ["A. 1989","B. 1991","C. 2000","D. 2016"],
            ["A. Lonely Island","B. Smosh","C. Monty Python","D. SNL"],
            ["A. True","B. False", "C. sometime", "D. What's Earth?"]]     #2D LIST

new_game()

while play_again():
    new_game()

print("Bye! See you again")