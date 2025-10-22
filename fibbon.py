# Fibonacci sequence or list generator

n = int(input("You want a series of how many fibo: "))

def fibbon(n):

  fibbon_seq = [0, 1]

  for i in range (2, n):
    next_no = fibbon_seq[i-1] + fibbon_seq[i-2]
    fibbon_seq.append(next_no)

  return f"A fibonacci Sequence of {n} is: {fibbon_seq}"


fib = fibbon(n)
print(fib)
