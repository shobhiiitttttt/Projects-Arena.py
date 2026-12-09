import  random

num = random.randint(1,10)
tries = 0
while True :
    
    guess = int(input("Take a guess between 1 and 10 : - "))
    if num == guess:
        tries += 1
        print(f"You have guessed the right number and you took total {tries} tries.")
        break
    elif num > guess:
        tries += 1
        print("Oops, Go a little higher.")
    elif num < guess:
        tries += 1
        print("Oops, Go a little lower.")
    else:
        tries += 1
        print("Sorry, you guessed it wrong.")
