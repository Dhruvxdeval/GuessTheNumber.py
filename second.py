import random 

top_of_range = input("Type a Number: ")

if top_of_range.isdigit():
    top_of_range = int(top_of_range)

    if top_of_range <= 0:
        print('Type a larger number next time.')
        quit()
else :
    print('Please type a number next time.')
    quit()

random_number = random.randint(0,top_of_range)
guesses = 0 
while True:
    guesses += 1
    user_guess = input("make a guess:")
    if user_guess.isdigit():
        user_guess = int(user_guess)
    else:
        print("Plese type a number next time.")
        continue

    if user_guess == random_number:
        print("You got it !")
        break    
    elif user_guess > random_number:
        print("Think smaller >>")
    else:
        print("think bigger boii<<")

print("you get it in",guesses,"guesses")