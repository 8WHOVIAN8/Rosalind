with open('rosalind_revc.txt') as revc:
  s = revc.read().strip()

pair = {'A' : 'T', 'T' : 'A', 'C' : 'G', 'G' : 'C'}
result = ''

for ch in reversed(s):
  result += pair[ch]

print(result)
