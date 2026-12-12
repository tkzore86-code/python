secret= random.randint(1,50)
attempts=5
print ("welcome to the number guessing game!")
print("i have picked a secret number between 1 to 50.")
print(f"lives reaming:")

while attempts>0:
    guess=int(input("enter your guess(1-50):"))
    if guess==secret:
        print(f"congratulation you guess the secret number!")
        break
    else:
        attempts-=1
        diff=abs(secret-guess)

        if diff<=3:
            print("hot you are very close.")
        elif diff<=8:
            print("warm! you are  getting closer.")
        elif diff<=15:
            print(" cold still a bit far.")
        else:
            print("ice cold way off.")

        if attempts>0:
            print(f"reaming lives:")
        else:
            print(f"\n game over you ran out of lives.")