from itertools import count
import random

jackpot = random.randint(1, 100)
count = 1

guess = int(input("Take a guess (1-100): "))

while guess != jackpot:
    if guess > jackpot:
        print("Guess lower 👎")
    else:
        print("Guess higher 👍")

    guess = int(input("Take another guess: "))
    count += 1

print("7 crore 🎉")
print("You took",count, "attempts")