# Fibonacci sequence generator

def fibonacci(n):

    ## series or collection of numbers
    fib_sequence = [0, 1]  # Starting values F0 = 0, F1 = 1
    ## print(type(fib_sequence)) class list
    
    # Generate Fibonacci numbers up to n terms
    for i in range(2, n):
        next_num = fib_sequence[i-1] + fib_sequence[i-2]
        fib_sequence.append(next_num)
    
    return fib_sequence

# Example: Generate first 10 Fibonacci numbers n = 10
n = int(input("Fibonacci sequence for: "))
fib_numbers = fibonacci(n)

## print("Fibonacci sequence:")
print(", ".join(map(str, fib_numbers)))


## \(F_{2}=F_{1}+F_{0}=1+0=1\) \(F_{3}=F_{2}+F_{1}=1+1=2\) \(F_{4}=F_{3}+F_{2}=2+1=3\) The sequence begins: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34.
