## Factorial
n = int(input("Enter number that is not negative: "))
def factorials():
    if n < 0:
      print("There are no factorials for negative numbers.")
    else:
      factorial = 1
      if n == 0 or n == 1:
        factorial = 1
      else:
        for i in range (1, n+1):
          factorial *= i
      return f"factorial of {n} is: {factorial}"
fact = factorials()
print(fact)

