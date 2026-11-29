# Brandon Hamilton
# 11/29/2026
# P4HW2
# This program calculates pay for multiple employees, including
# overtime pay, regular pay, and gross pay. The program keeps
# processing employees until the user enters "Done". It then
# displays totals for all employees.

"""
PSEUDOCODE

1. Initialize totals:
   - total_overtime
   - total_regular
   - total_gross
   - employee_count

2. Ask user for employee name.

3. While employee name is not "Done":
   a. Ask for hours worked.
   b. Ask for pay rate.

   c. Determine overtime hours:
      - If hours > 40:
          overtime_hours = hours - 40
          regular_hours = 40
      - Else:
          overtime_hours = 0
          regular_hours = hours

   d. Calculate:
      - Overtime pay
      - Regular pay
      - Gross pay

   e. Display employee pay information.

   f. Add employee amounts to running totals.

   g. Increase employee counter.

   h. Ask for next employee name.

4. When employee name equals "Done":
   Display:
      - Total number of employees
      - Total overtime pay
      - Total regular pay
      - Total gross pay
"""

# Initialize totals
total_overtime = 0
total_regular = 0
total_gross = 0
employee_count = 0

# Get first employee name
employee_name = input("Enter employee's name or 'Done' to terminate: ")

# Sentinel-controlled loop
while employee_name != "Done":

    hours_worked = float(input("How many hours did " + employee_name + " work? "))
    pay_rate = float(input("What is " + employee_name + "'s pay rate? "))

    # Calculate overtime
    if hours_worked > 40:
        overtime_hours = hours_worked - 40
        regular_hours = 40
    else:
        overtime_hours = 0
        regular_hours = hours_worked

    overtime_pay = overtime_hours * (pay_rate * 1.5)
    regular_pay = regular_hours * pay_rate
    gross_pay = regular_pay + overtime_pay

    # Display employee information
    print()
    print("----------------------------------------")
    print("Employee name:", employee_name)
    print("----------------------------------------")
    print(f"{'Hours Worked':<15}{'Pay Rate':<12}{'OverTime':<12}{'OverTime Pay':<15}{'RegHour Pay':<15}{'Gross Pay'}")
    print("--------------------------------------------------------------------------------")
    print(f"{hours_worked:<15.1f}{pay_rate:<12.2f}{overtime_hours:<12.1f}{overtime_pay:<15.2f}{regular_pay:<15.2f}{gross_pay:.2f}")
    print()

    # Add to totals
    total_overtime += overtime_pay
    total_regular += regular_pay
    total_gross += gross_pay
    employee_count += 1

    # Get next employee
    employee_name = input("Enter employee's name or 'Done' to terminate: ")

# Display final totals
print("\n----------Totals----------")
print(f"Total number of employees entered: {employee_count}")
print(f"Total amount paid for overtime: ${total_overtime:.2f}")
print(f"Total amount paid for regular hours: ${total_regular:.2f}")
print(f"Total amount paid in gross: ${total_gross:.2f}")