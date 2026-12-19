from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
DATA_FILE = SCRIPT_DIR / 'data' / 'rosalind_seto.txt'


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
		n = int(f.readline().strip())
		A = set(map(int, f.readline().strip()[1:-1].split(', ')))
		B = set(map(int, f.readline().strip()[1:-1].split(', ')))

	U = {i for i in range(1, n + 1)}

	union = A | B
	intersection = A & B
	sd_AB = A - B
	sd_BA = B - A
	sc_A = U - A
	sc_B = U - B



	print(union)
	print(intersection)
	print(sd_AB)
	print(sd_BA)
	print(sc_A)
	print(sc_B)