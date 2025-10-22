## Factorial calculator in Python

## We have two conditions for calculating factorials 
## 1) non-negative number
## 2) result for 0 or 1 is 1

## Prompt the user for input
n = int(input("Enter a non-negative integer: "))

## Check for negative input
if n < 0:
    print("Sorry, factorial does not exist for negative numbers.")
else:
    factorial = 1
    ## 0! and 1! are both 1
    if n == 0 or n == 1:
        factorial = 1
    else:
        for i in range(1, n + 1):
            ## print(i) last number is never taken to be within the range

            factorial = factorial * i  ## multiply factorial by each number up to n
            """

            let n = 6 n+1=7, print 1, 2, 3, 4, 5, 6
            Take result of a multiplication put it in a container called factorial
            We are using the updated factorial in each and every iteration
            factorial = 1*1 = 1
            factorial = 1*2 = 2
            factorial = 2*3 = 6
            factorial = 6*4 = 24
            factorial = 24*5 = 120
            factorial = 120*6 =720
            
            """

    print(f"The factorial of {n} is {factorial}.")
