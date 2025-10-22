

n=3
def fibo():
  if n==0 or n==1 or n==2:
    print(n)
  else:
    m=(n-1)
    o=(n-2)
    return f'N{n}: {m + o}'
fibo = fibo()

print(fibo)


