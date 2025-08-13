import random
name = input("may i ask your name: ")
print(f"hello, {name} welcome to guess the number")
number_to_guess = random.randint(1, 100)
attempt = 0
print("i've chosen a number from 1 to 10, can you guess it?")
if number_to_guess % 2 == 0: 
        print("the number is even")
else:
        print("the number is odd")
while True:
        guess = int(input("enter your number: "))
        attempt += 1
        if guess == number_to_guess: 
         print("you are correct")
         print("you have guessed it correctly in: ", attempt, "attempts")
         break
        else:
         print("you are wrong")
            