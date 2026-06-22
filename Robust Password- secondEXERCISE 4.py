# Function to check credentials and return validation details
def validate_credentials(username, password):
    # Initialize variables and tracking list
    errors = []
    
    # --- Username Validation ---
    # Check length
    if len(username) < 6:
        errors.append("Username must be 6 or more characters long.")
    
    # Check for empty spaces
    if " " in username:
        errors.append("Username cannot contain spaces.")
        
    # Check if first character is a letter
    if len(username) > 0 and not username[0].isalpha():
        errors.append("Username must start with a letter.")
        
    # --- Password Counter Initialization ---
    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False
    
    # Loop through password to count character types
    for char in password:
        if char.isupper():
            has_upper = True
        elif char.islower():
            has_lower = True
        elif char.isdigit():
            has_digit = True
        elif not char.isalnum(): # If it is not alphanumeric, it is special
            has_special = True

    # --- Password Validation ---
    if len(password) < 8:
        errors.append("Password must be 8 or more characters long.")
    if not has_upper:
        errors.append("Password must contain at least one uppercase letter.")
    if not has_lower:
        errors.append("Password must contain at least one lowercase letter.")
    if not has_digit:
        errors.append("Password must contain at least one number.")
    if not has_special:
        errors.append("Password must contain at least one special character.")

    # Create a dictionary to return results
    result_dict = {
        "status": len(errors) == 0, # True if no errors, False otherwise
        "error_messages": errors
    }
    return result_dict


# Function to generate helpful enhancement tips
def generate_suggestions(password):
    tips = []
    if len(password) < 8:
        tips.append("Try adding more characters to increase length.")
    if not any(c.isupper() for c in password):
        tips.append("Capitalize at least one alphabetical character.")
    if not any(c.isdigit() for c in password):
        tips.append("Add a numerical digit (0-9).")
    if not any(not c.isalnum() for c in password):
        tips.append("Add a symbol like !, @, #, $, or %.")
    return tips


# --- Test the Functions with 6 Combinations ---
test_cases = [
    ("alex", "123"),                        # Invalid username and password
    ("alexmercer", "securepass"),           # Missing uppercase, digit, and symbol
    ("1stUser", "ValidPass123!"),           # Username starts with a number
    ("user name", "ValidPass123!"),         # Username contains a space
    ("alexmercer", "ValidPass123!"),        # COMPLETELY VALID
    ("john_doe", "Password!")               # Password missing a number
]

print("\n--- EXERCISE 4 VALIDATIONS ---")
for user, pwd in test_cases:
    report = validate_credentials(user, pwd)
    print(f"\nTesting Credentials -> Username: '{user}', Password: '{pwd}'")
    print("Valid Status:", report["status"])
    
    if not report["status"]:
        print("Errors Found:")
        for err in report["error_messages"]:
            print(" -", err)
        print("Suggestions:", generate_suggestions(pwd))