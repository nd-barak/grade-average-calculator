"""Weighted average calculator (grades out of 20)."""


def read_number(message, minimum, maximum):
    """Ask again until the input is a number between minimum and maximum."""
    while True:
        text = input(message).strip().replace(",", ".")  # accepts 12,5
        try:
            number = float(text)
        except ValueError:
            print("  That is not a number.")
            continue
        if minimum <= number <= maximum:
            return number
        print(f"  The value must be between {minimum} and {maximum}.")


def calculate_average(grades, coefficients):
    """Return the weighted average, or None if there are no grades."""
    total_points = 0
    total_coefficients = 0
    for grade, coefficient in zip(grades, coefficients):
        total_points += grade * coefficient
        total_coefficients += coefficient
    if total_coefficients == 0:
        return None
    return total_points / total_coefficients


def main():
    print("=== Grade Average Calculator ===")
    grades = []
    coefficients = []

    while True:
        grades.append(read_number("\nGrade (out of 20): ", 0, 20))
        coefficients.append(read_number("Coefficient: ", 0.1, 100))

        answer = input("Add another grade? (y/n): ").strip().lower()
        if answer != "y":
            break

    average = calculate_average(grades, coefficients)
    print(f"\nNumber of grades: {len(grades)}")
    print(f"Average: {average:.2f}/20")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram stopped.")
