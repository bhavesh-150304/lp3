# Recursive Fibonacci Function
def fibonacci_recursive(n):
    if n <= 1:
        return n
    else:
        return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


# Non-Recursive (Iterative) Fibonacci Function
def fibonacci_iterative(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for i in range(2, n + 1):
        a, b = b, a + b
    return b


# Driver code
n = int(input("Enter the number of terms: "))

print("\nRecursive Fibonacci:")
for i in range(n):
    print(fibonacci_recursive(i), end=" ")

print("\n\nNon-Recursive (Iterative) Fibonacci:")
for i in range(n):
    print(fibonacci_iterative(i), end=" ")
