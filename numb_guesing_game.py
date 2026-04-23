user_input = int(input("Guess the number between 1 to 10:"))

guess = 6
while (guess != user_input):
    if (guess>user_input):
        print("It's Lower, Please try again!")
    else:
        print("It's higher, Please try again!")
    user_input = int(input("Guess again:"))
print("Wow, It's correct!")

