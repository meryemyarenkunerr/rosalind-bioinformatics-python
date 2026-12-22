from pathlib import Path
from math import log10

SCRIPT_DIR = Path(__file__).resolve().parent
DATA_FILE = SCRIPT_DIR / 'data' / 'rosalind_eval.txt'


if __name__ == '__main__':
	with open(DATA_FILE) as f:
		n = int(f.readline().strip())
		dna = f.readline().strip()
		A = list(map(float, f.readline().strip().split()))

	gc = dna.count('G') + dna.count('C')
	at = len(dna) - gc
	positions = n - len(dna) + 1

	B = list()
	for x in A:
		p = (x / 2) ** gc * ((1 - x) / 2) ** at
		B.append(round(positions * p, 3))
	print(*B)