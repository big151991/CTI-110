# Brandon Hamilton
# 11/29/2026
# P4LAB2
# This program displays a multiplication table for a positive
# integer from 1 to 12. Negative integers are not accepted.
# The user can choose to run the program again or exit.

# PSEUDOCODE
# 1. Set a variable to control the program loop.
# 2. While the user wants to continue:
#    a. Ask the user to enter an integer.
#    b. If the integer is 0 or greater:
#       - Use a for loop to display the multiplication table
#         from 1 through 12.
#    c. Otherwise:
#       - Display a message that negative values are not accepted.
#    d. Ask the user if they want to run the program again.
#    e. If they enter "yes", repeat the program.
#    f. If they enter "no", end the program.
# 3. Display a goodbye message and terminate.

run_again = "yes"

while run_again.lower() == "yes":

    number = int(input("Enter an integer: "))

    if number >= 0:
        for i in range(1, 13):
            print(f"{number} * {i} = {number * i}")
    else:
        print("This program does not handle negative values.")

    run_again = input("Would you like to run the program again? (yes/no): ")

print("Exiting program...")