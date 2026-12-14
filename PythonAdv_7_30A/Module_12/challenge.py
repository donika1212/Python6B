# Requirements: OOP Python BMI Calculator
# - Create a console-based Python application that calculates BMI based on user input.
# - Prompt the user for their name, age, weight (kg), and height (m).
# - Create an abstract base class Person with abstract methods calculate_bmi() and get_bmi_category(), and a concrete method print_info().
# - Use the @property decorator and setter methods to encapsulate weight and height.
# - Create Adult and Child classes inheriting from Person.

# Adult class:
# - Calculate BMI using weight / height².
# - Categorize BMI as:
#   - Underweight: BMI < 18.5
#   - Normal weight: 18.5 ≤ BMI < 24.9
#   - Overweight: 24.9 ≤ BMI < 29.9
#   - Obese: BMI ≥ 29.9

# Child class:
# - Calculate BMI using the standard formula and apply the specified adjustment factor, if provided.
# - Categorize BMI as:
#   - Underweight: BMI < 14
#   - Normal weight: 14 ≤ BMI < 18
#   - Overweight: 18 ≤ BMI < 24
#   - Obese: BMI ≥ 24

# - Create a BMIApp class with the following methods:
# - add_person(person): Adds a person to the self.people list.
# - collect_user_data(): Collects and validates user input and creates an Adult or Child object based on age.
# - print_results(): Displays each person's information, BMI, and category.
# - run(): Repeatedly collects data until the user chooses to exit, then displays all results.
# - Validate inputs to prevent invalid ages, weights, and heights.
# - Use if __name__ == "__main__": to start the application.
# - Optional: Implement a basic graphical user interface using tkinter after completing the core requirements.