seqs = {}

with open('rosalind_gc.txt') as f:
    for line in f:
        line = line.strip()
        if line.startswith('>'):
            name = line[1:]        
            seqs[name] = ''
        else:
            seqs[name] += line    

best_name = ''
best_gc = 0

for name, seq in seqs.items():
    gc = (seq.count('G') + seq.count('C')) / len(seq) * 100
    if gc > best_gc:
        best_gc = gc
        best_name = name

print(best_name)
print(f'{best_gc:.6f}')
