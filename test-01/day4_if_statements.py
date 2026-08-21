# Week 2 - Day 4: if Statements Practice Exercises
# Topics Covered: Conditions, Indentation, Code blocks, if, else, and Flow of execution

# Question 1: Write an if statement that checks if a variable speed is greater than 60 and prints "Speed limit exceeded!" if true.
# Hint: Declare `speed = 65` first. Use `if speed > 60:` and indent the print statement on the next line.

# Question 2: Write an if-else statement to check if a number is positive or negative. Print appropriate messages for both cases.
# Hint: If the number is greater than or equal to 0, print "Positive". Otherwise, in the `else` block, print "Negative".
num = float(input("enter your favourite number: "))
if num < 0:
    print("Ng")

else: print("Pv")


# Question 3: Write an indented block of code representing a simple flow where multiple prints are executed inside a single conditional block.
# Hint: If a user is logged in, print "Welcome back!" AND "Loading your profile..." in the same block by indenting both print lines.

# Question 4: Demonstrate how python requires consistent indentation for code blocks. Show a commented-out example of an indentation error.
# Hint: Python will raise an `IndentationError` if statements inside the same block are not aligned with the same number of spaces.

# Question 5: Explain in a written comment how the flow of execution moves when an if condition evaluates to False and an else block is present.
# Hint: Explain how the code inside the `if` block is skipped entirely, and the interpreter jumps directly to execute the `else` block.
