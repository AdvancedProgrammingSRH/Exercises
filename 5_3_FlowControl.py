#Compute the factorial of a user-input number using a for loop, then rewrite it using a while loop, and compare their syntactic clarity.
# Using a for loop
num = int(input("Enter a positive integer to compute its factorial: ")) 
factorial_for = 1
for i in range(1, num + 1):
    factorial_for *= i
print(f"The factorial of {num} using for loop is: {factorial_for}")
