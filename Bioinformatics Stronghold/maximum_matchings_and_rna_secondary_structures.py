from pathlib import Path
from math import perm

SCRIPT_DIR = Path(__file__).resolve().parent
DATA_FILE = SCRIPT_DIR / 'data' / 'rosalind_mmch.txt'


if __name__ == '__main__':
	with open(DATA_FILE, 'r') as f:
		lines = f.read().strip().splitlines()
		rna = ''.join(lines[1:])

	count_A = rna.count('A')
	count_U = rna.count('U')
	count_C = rna.count('C')
	count_G = rna.count('G')

	au_matchings = perm(max(count_A, count_U), min(count_A, count_U))
	gc_matchings = perm(max(count_C, count_G), min(count_C, count_G))

	print(au_matchings * gc_matchings)