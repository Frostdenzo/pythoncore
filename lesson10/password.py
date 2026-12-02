def check_password(password:str):
    result = []
    if len(password) < 8:
        result.append("пароль має бути довшим за 7 символів.")

    has_digit = False
    has_upper = False
    has_lower = False
    has_spec = False
    spec_symbols = "!@#$%^&*()-_=+[]{};:,.<>?/"

    for char in password:
        if char.isdigit():
            has_digit = True
        elif char.isupper():
            has_upper = True
        elif char.islower():
            has_lower = True
        elif char in spec_symbols:
            has_spec = True

    if has_digit == False:
        result.append("пароль повинен містити цифри.")
    if has_upper == False:
        result.append("пароль повинен містити великі літери.")
    if has_lower == False:
        result.append("пароль повинен містити малі літери.")
    if has_spec == False:
        result.append("пароль повинен містити спеціальні символи.")

    return result

password = input("password: ")
print(check_password(password))
