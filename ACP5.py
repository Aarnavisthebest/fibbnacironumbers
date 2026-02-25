print("Welcome to ATB Corps's FIbbonacci Calculator!")
print("This program will calculate the Fibonacci sequence up to a certain number of terms use recuresive.")
def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)
num = int(input("Enter the number of terms you want to calculate: "))
print("Fibonacci sequence:")
for i in range(num):
    print(fibonacci(i))
