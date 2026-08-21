# Week 2 - Day 5: elif & Nested Conditions Practice Exercises
# Topics Covered: elif, Multiple conditions, Nested if, Common condition mistakes, Separate if vs elif

# Question 1: Use an if-elif-else block to categorize a student's score into letter grades (A, B, C, D, F) based on standard boundaries.
# Hint: Check for the highest range first (score >= 90) and work your way down using elif statements, ending with an else for scores < 60.
score = int(input("Enter your score (0-100): "))

if score > 100 or score < 0:
    print("Invalid score.")
    exit()

# Determine the letter grade using if-elif-else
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

print("Grade:", grade)

# Question 2: Write nested if statements to determine access to a ride. Check if age >= 12, and then if height >= 140 cm inside that.
# Hint: The second check (height) must be written inside the first check's block, meaning it will be double-indented (8 spaces).

# Question 3: Write an explanation inside a comment describing the difference between consecutive 'if' statements and 'if-elif' chains.
# Hint: Note that multiple separate 'if' conditions can all execute, while in an 'if-elif' chain, only the first matching block executes.

# Question 4: Write a commented example of a common conditional mistake where the order of checked conditions blocks a specific result.
# Hint: If you write `if score >= 50: print("Pass")` before `elif score >= 85: print("Honor")`, a score of 90 will trigger "Pass" and ignore "Honor".

# Week 2 — Operators & Decision Making
