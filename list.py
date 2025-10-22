# ls = []
# f_number = 1
# l_number = 1
# ls.append(f_number)
# print(ls)
# ls.append(f_number+l_number)
# print(ls)
# ls.append(l_number)
# print(ls)

# row_2 = [1, 2, 1]
# row_3 = [1, 3, 3, 1]
# print(row_3)
# row_4 = [f_number, row_3[0]+row_3[1], row_3[1]+row_3[2], row_3[2]+row_3[3], l_number]
# print(row_4)

# next_number = row_3[0]+row_3[1] # next number = 4


n = int(input("How many rows do you want? "))

def PascalsTriangle():
  row_0 = [0]
  row_1 = [1, 1]
  row_2 = [1, 2, 1]
  f_number = 1
  l_number = 1

  if n == 0 or n == 1:
    print(f"   {", ".join(map(str, row_0))}\n {", ".join(map(str, row_1))}\n{", ".join(map(str, row_2))}")
  else:
    next_row=[]
    next_number = 0

    for i in range(0, len(row_2)):
      if i+1 < len(row_2):
        next_row.append(f_number)
        next_number = row_2[i]+row_2[i+1]
        next_row.append(next_number)
        
    print(next_row)
pt = PascalsTriangle()