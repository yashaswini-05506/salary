import sys

def calculate_bonus(salary_string, bonus_percent_string):
    try:
        # Convert string arguments to float
        salary = float(salary_string)
        bonus_percent = float(bonus_percent_string)

        # Calculate bonus and total salary
        bonus = (bonus_percent / 100) * salary
        total_salary = salary + bonus

        # Display results
        print(f"Bonus Amount: ₹{bonus:.2f}")
        print(f"Total Salary after Bonus: ₹{total_salary:.2f}")
    except ValueError:
        print("Invalid input. Please enter numeric values for salary and bonus percentage.")

# Entry point
if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python salary.py <salary> <bonus_percent>")
        sys.exit(1)
    calculate_bonus(sys.argv[1], sys.argv[2])
