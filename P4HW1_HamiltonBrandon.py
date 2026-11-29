# Brandon Hamilton
# 11/29/2026
# P4HW1
# This program collects test scores, validates that each score
# is between 0 and 100, drops the lowest score, calculates the
# average of the remaining scores, and displays a letter grade.

"""
PSEUDOCODE

1. Ask the user how many scores they want to enter.
2. Create an empty list to store the scores.
3. Use a loop to collect each score.
4. For each score entered:
    a. Check if the score is between 0 and 100.
    b. If not valid, display an error message.
    c. Keep asking until a valid score is entered.
    d. Add the valid score to the list.
5. Find the lowest score in the list.
6. Remove the lowest score from the list.
7. Calculate the average of the remaining scores.
8. Determine the letter grade based on the average.
9. Display:
    - Lowest score
    - Modified score list
    - Average score
    - Letter grade
"""

# Ask user how many scores will be entered
num_scores = int(input("How many scores do you want to enter? "))

# Create score list
score_list = []

# Collect scores
for score_num in range(1, num_scores + 1):

    score = float(input(f"Enter score #{score_num}: "))

    while score < 0 or score > 100:
        print()
        print("INVALID Score entered!!!!")
        print("Score should be between 0 and 100")
        score = float(input(f"Enter score #{score_num} again: "))

    score_list.append(score)

# Find and remove lowest score
lowest_score = min(score_list)
score_list.remove(lowest_score)

# Calculate average
average_score = sum(score_list) / len(score_list)

# Determine letter grade
if average_score >= 90:
    letter_grade = "A"
elif average_score >= 80:
    letter_grade = "B"
elif average_score >= 70:
    letter_grade = "C"
elif average_score >= 60:
    letter_grade = "D"
else:
    letter_grade = "F"

# Display results
print("\n------------Results------------")
print(f"Lowest Score  : {lowest_score}")
print(f"Modified List : {score_list}")
print(f"Scores Average: {average_score:.2f}")
print(f"Grade         : {letter_grade}")
print("--------------------------------")