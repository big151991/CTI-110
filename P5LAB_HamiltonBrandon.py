# Brandon Hamilton
# 11/29/2026
# P5LAB
# Simulates a self-checkout machine and
# calculates the customer's change.

import random

# Function to disperse change into dollars and coins
def disperse_change(change):

    # Convert to pennies
    change = round(change * 100)

    dollars = change // 100
    change %= 100

    quarters = change // 25
    change %= 25

    dimes = change // 10
    change %= 10

    nickels = change // 5
    change %= 5

    pennies = change

    print("\nChange is:")

    if dollars > 0:
        print(f"{dollars} Dollar(s)")
    if quarters > 0:
        print(f"{quarters} Quarter(s)")
    if dimes > 0:
        print(f"{dimes} Dime(s)")
    if nickels > 0:
        print(f"{nickels} Nickel(s)")
    if pennies > 0:
        print(f"{pennies} Pennie(s)")
    if (dollars + quarters + dimes + nickels + pennies) == 0:
        print("No change")


def main():

    # Generate random amount owed
    amount_owed = round(random.uniform(0.01, 100.00), 2)

    print(f"You owe: ${amount_owed}")

    # Get cash from customer
    cash = float(input("How much cash will you put in the self-checkout? $"))

    # Calculate change
    change_owed = round(cash - amount_owed, 2)

    print(f"Change owed: ${change_owed}")

    # Display change breakdown
    disperse_change(change_owed)


# Call main function
main()