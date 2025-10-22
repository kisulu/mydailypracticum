n = int(input("How many rows do you want? "))

def PascalsTriangle(row):

  if n == 0 or n == 1:
    print(f"   {", ".join(map(str, row_0))}\n {", ".join(map(str, row_1))}\n{", ".join(map(str, row_2))}")
  else:
    print(f"   {", ".join(map(str, row_0))}\n\n {", ".join(map(str, row_1))}\n\n{", ".join(map(str, row_2))}\n")

    ##-------- replace underscore with j.--------------##
    ## This loop generates the next rows of Pascal's Triangle.
    for _ in range(n - 3): 
      next_row = [f_number]

      ##-------- This loop generates numbers in the nth row. --------------##
      for i in range(len(row)-1):
        next_number = row[i] + row[i+1]
        next_row.append(next_number)
      next_row.append(l_number)
      row = next_row
      print(f"{", ".join(map(str, row))}\n")   

row_0 = [0]
row_1 = [1, 1]
row_2 = [1, 2, 1]
f_number = 1
l_number = 1

pt = PascalsTriangle(row_2)

## I want us to format the pascal triangle properly. 
## so that it looks like a triangle.
## for example if n = 5, the output should be like this:
##        1
##      1, 1
##    1, 2, 1
##  1, 3, 3, 1
##1, 4, 6, 4, 1
## I want us to use string formatting to achieve this.
