with open('rosalind_hamm.txt') as f:
    s, t = f.read().split()

count = 0
for i in range(len(s)):
    if s[i] != t[i]:
        count += 1

print(count)
