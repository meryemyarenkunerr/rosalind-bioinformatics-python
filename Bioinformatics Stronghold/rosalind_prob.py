from pathlib import Path
from math import log10

SCRIPT_DIR = Path(__file__).resolve().parent
DATA_FILE = SCRIPT_DIR / 'data' / 'rosalind_prob.txt'


def common_log(gc, at, x):
	return gc * log10(x / 2) + at * log10((1 - x) / 2)


if __name__ == '__main__':
	with open(DATA_FILE) as f:
		s = f.readline().strip()
		A = list(map(float, f.readline().split()))

	gc_count = s.count('G') + s.count('C')
	at_count = len(s) - gc_count

	B = list()
	for x in A:
		B.append(round(common_log(gc_count, at_count, x), 3))

	print(*B)