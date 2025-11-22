#Use a for loop with the range() function and an if statement to print all even numbers between 1 and 50, then rewrite it using a single while loop.
print("even Numbers")
for i in range(2,51,2):
    print(i,end=" ")
print("\nUsing while loop:")
num = 2
while num <= 50:
    print(num,end=" ")
    num += 2    
print("\n")