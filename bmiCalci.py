# Handling Exceptions for invalid input
def valid_input(prompt):
    
    while True:
        try:
            value_str = input(prompt).strip()
            
            if not value_str:
                print("Input cannot be empty. Please enter a value.")
                continue

            value = float(value_str)
            
            if value <= 0:
                print("Value must be a positive number.")
                continue
            
            return value
        
        except ValueError:
            # Handles, if input is non-numeric
            print("Invalid input. Please enter a number.")

def bmi_calculator():
    """Calculates the BMI and provides a classification."""
    
    print("Welcome to the Body Mass Index Calculator")
    print("For calculating your BMI, we need your weight in kilograms (kg) and height in meters (m).")

    weight = valid_input("\nEnter your weight in kilograms (kg): ")
    
    height = valid_input("Enter your height in meters (m): ")

    bmi = weight / (height ** 2)
    
    print(f"\nYour calculated BMI is: {bmi:.2f} kg/m^2")

    if bmi < 18.5:
        category = "Underweight"
        
    elif 18.5 <= bmi < 25.0:
        category = "Normal weight"
        
    elif 25.0 <= bmi < 30.0:
        category = "Overweight"

    else: 
        category = "Obesity"
        

    print(f"Based on your BMI, you are classified as: {category}")

if __name__ == "__main__":
    bmi_calculator()