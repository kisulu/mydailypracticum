## Calculating Factorials with Python

## Ask user to enter input
Number = int(input("Enter a positive number: "))
## print(Number)

if Number < 0:
  print("There are no factorials for negative numbers!")

else:
  factorial = 1
  if Number == 0 or Number == 1:
    factorial = 1
  else:
    for any_number in range(1, Number+1):
      factorial = factorial * any_number
  
print(f"{Number} Factorial is {factorial}")

