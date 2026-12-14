from pathlib import Path
from itertools import product

SCRIPT_DIR = Path(__file__).resolve().parent
DATA_FILE = SCRIPT_DIR / 'data' / 'rosalind_kmer.txt'


if __name__ == '__main__':
	with open(DATA_FILE) as f:
		entries = f.read().strip().split('\n')
		dna = ''.join(entries[1:])

	kmers = {}
	for kmer in product('ACGT', repeat= 4):
		kmers[''.join(kmer)] = 0

	for i in range(0, len(dna) - 3):
		kmers[dna[i:i + 4]] += 1

	print(*kmers.values())