from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
DATA_FILE = SCRIPT_DIR / 'data' / 'rosalind_sset.txt'


def read_fasta(path):
	with open(path) as f:
		entries = f.read().strip().split('>')
		data = list()
		for entry in entries:
			if entry:
				lines = entry.strip().splitlines()
				sequence = ''.join(lines[1:])
				data.append(sequence)
	return data

if __name__ == '__main__':
	with open(DATA_FILE) as f:
		n = int(f.read().strip())

	print((2 ** n) % 1_000_000)