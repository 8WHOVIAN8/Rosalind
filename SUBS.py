with open('rosalind_subs.txt') as f:
    s, t = f.read().split()

result = []
pos = s.find(t)
while pos != -1:
    result.append(pos + 1)
    pos = s.find(t, pos + 1)

print(*result)
