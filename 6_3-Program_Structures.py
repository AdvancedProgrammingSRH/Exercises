#Write a function with a variable named x, and an outer script with a global variable x. Inside the function, print x and explain which scope's x was used based on the LEGB rule.
# GLOBAL scope variable
x = "global"

def outer_function():
    # ENCLOSING scope variable
    x = "enclosing"

    def inner_function():
        # LOCAL scope variable
        x = "local"
        print(f"Inner scope (L): {x}") # Uses Local 'x'

    inner_function()
    print(f"Outer scope (E): {x}") # Uses Enclosing 'x'

outer_function()
print(f"Global scope (G): {x}") # Uses Global 'x'
print(f"Built-in scope (B): {len}") # Example of Built-in name