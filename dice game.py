import random

print("=== Dice Game ===")

# Player names
p1 = input("Player 1 name: ")
p2 = input("Player 2 name: ")

# Scores
s1 = 0
s2 = 0

rounds = int(input("How many rounds? "))

for i in range(rounds):
    print("\nRound", i + 1)

    input(p1 + " press Enter to roll ")
    d1 = random.randint(1, 6)
    print(p1, "got", d1)
    s1 += d1

    input(p2 + " press Enter to roll ")
    d2 = random.randint(1, 6)
    print(p2, "got", d2)
    s2 += d2

    print("Score:", p1, "=", s1, "|", p2, "=", s2)

# Result
print("\nFinal Score:", p1, "=", s1, "|", p2, "=", s2)

if s1 > s2:
    print(p1, "wins!")
elif s2 > s1:
    print(p2, "wins!")
else:
    print("It's a tie!")
