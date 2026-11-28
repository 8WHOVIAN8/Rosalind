# Counting DNA Nucleotides

with open('rosalind_dna.txt') as dna:
  s = dna.read()

A=C=G=T=0
for num in s:
  if num == 'A':
    A += 1
  elif num == 'C':
    C += 1
  elif num == 'G':
    G += 1
  elif num == 'T':
    T +=1

print (A, C, G, T)
