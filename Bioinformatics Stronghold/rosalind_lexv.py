from pathlib import Path
from itertools import product

SCRIPT_DIR = Path(__file__).resolve().parent
DATA_FILE = SCRIPT_DIR / 'data' / 'rosalind_lexv.txt'


if __name__ == '__main__':
	with open(DATA_FILE) as f:
		alphabet = f.readline().strip().split()
		n = int(f.readline().strip())

	result = []
	for i in range(1, n + 1):
		for j in product(alphabet, repeat= i):
			result.append(''.join(j))

	rank = {c: i for i, c in enumerate(alphabet)}
	result.sort(key= lambda s: [rank[c] for c in s])

	for s in result:
		print(s)