from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
DATA_FILE = SCRIPT_DIR / 'data' / 'rosalind_rstr.txt'


if __name__ == '__main__':
	with open(DATA_FILE) as f:
		N, x = map(float, f.readline().strip().split())
		dna = f.readline().strip()

	gc_count = dna.count('G') + dna.count('C')
	at_count = len(dna) - gc_count

	p = (x / 2) ** (gc_count) * ((1 - x) / 2) ** (at_count)
	result = 1 - ((1 - p) ** N)
	print(f"{result:.3f}")