from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
DATA_FILE = SCRIPT_DIR / 'data' / 'rosalind_kmp.txt'


if __name__ == '__main__':
	with open(DATA_FILE) as f:
		_ = f.readline()
		dna = ''.join(f.read().strip().splitlines())

	P = [0] * len(dna)
	k = 0
	for i in range(1, len(dna) - 1):
		while k > 0 and dna[i] != dna[k]:
			k = P[k - 1]
		if dna[i] == dna[k]:
			k += 1
		P[i] = k

	print(*P)