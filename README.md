# Rosalind

Working through [Rosalind](https://rosalind.info) problems to learn bioinformatics algorithms.

Note : For each problem I write my own solution first, then note what I learned (any cleaner approach, biology etc). 

## Bioinformatics Stronghold

| # | ID | Problem | Biology I learned | Notes on the approach |
|---|----|---------|-------------------|-----------------------|
| 1 | [DNA](DNA.py) | Counting DNA Nucleotides | | def qt(s) 이렇게 함수를 정의 후, s.count("A") 사용 가능 |
| 2 | [RNA](RNA.py) | Transcribing DNA into RNA | | replace로 대체 |
| 3 | [REVC](REVC.py) | Complementing a Strand of DNA | | strip()으로 마지막 띄어쓰기 삭제 필요, pair는 list와 다르게 짝지어진 pair가 출력 됨, 뒤에 한개씩 연결돼서 출력되게 += pair[ch] 사용 |
| 4 | [FIB](FIB.py) | Rabbits and Recurrence Relations | | 문자열<->숫자, .append로 끝에 값 추가 |
| 5 | [GC](GC.py) | Computing GC Content | | .startswith() |
| 6 | [HAMM](HAMM.py) | Counting Point Mutations | | split()은 줄바꿈도 같이 삭제 |
| 7 | [IPRB](IPRB.py) | Mendel's First Law | | map()은 모든 값에 같은 함수를 각각 적용 |
| 8 | [PROT](PROT.py) | Translating RNA into Protein | | range(시작, 끝, 간격), 끝 값은 포함되지 않는다 |
| 9 | [SUBS](SUBS.py) | Finding a Motif in DNA | Motif : Interval of nucleotides or of amino acids that has biological importance | *result : 리스트를 풀어서 값을 하나씩 따로 넘긴다 |


## Layout 

One script per problem, named after its Rosalind problem ID.
