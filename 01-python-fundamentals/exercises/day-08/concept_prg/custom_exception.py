class InvalidAgeError(Exception):
    pass


def register_user(name, age):

    if age < 18:
        raise InvalidAgeError("User must be at least 18 years old.")

    return f"{name} registered successfully."


try:
    message = register_user("Manoj", 25)

except InvalidAgeError as error:
    print(f"Registration failed: {error}")

else:
    print(message)

finally:
    print("Registration process completed.")