with open('rosalind_iprb.txt') as f:
    k, m, n = map(int, f.read().split())

total = k + m + n

re = (n * (n - 1)         
             + n * m             
             + m * (m - 1) / 4    
             ) / (total * (total - 1))

print(round(1 - re, 5))
