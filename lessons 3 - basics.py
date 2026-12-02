name = "Ibo"
city = "Silistra"
age = 37

# 1. Plain text: no f, no braces. Always the same.
print("Hello!")

# 2. f-string: the braces get replaced by the variable's value
print(f"Hello {name}!")


# 3. Mixing several variables with text
print(f"{name} lives in {city} and is {age} years old.")

# 4. You can even do maths inside the braces
print(f"Next year {name} will be {age + 1}.")

# 5. Forgetting the f: the braces stay as plain text
print("Hello {name}!")

# 6. Quotes inside the braces: the WORD "name", not the variable
print(f"Hello {name}!")