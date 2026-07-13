# Simple grade calculator – no loops, no try/except

# Ask for the score (assumes a valid integer between 0 and 100)
score = int(input("Enter your score (0-100): "))
if score > 100 or score <= 0:
    print("tumhare dad negative score diye the")
    exit()
    
# Determine the letter grade using if‑elif‑else
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"


# Print the result
print("Your grade is:", grade)
