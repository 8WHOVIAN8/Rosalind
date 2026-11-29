with open('rosalind_fib.txt') as fib:
  n, k = fib.read().split()

n = int(n)
k = int(k)

rabbit = [1,1]

for i in range(2,n):
  new = rabbit[i-1] + k * rabbit[i-2]
  rabbit.append(new)

print(rabbit[n-1])
