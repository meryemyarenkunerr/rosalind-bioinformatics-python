from pathlib import Path
from math import comb

SCRIPT_DIR = Path(__file__).resolve().parent
DATA_FILE = SCRIPT_DIR / 'data' / 'rosalind_aspc.txt'


if __name__ == '__main__':
	with open(DATA_FILE) as f:
		n, m = map(int, f.read().strip().split())

	result = 0
	for i in range(m, n + 1):
		result += comb(n, i)
	print(result % 1_000_000)