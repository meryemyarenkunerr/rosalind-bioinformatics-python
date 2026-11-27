from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
DATA_FILE = SCRIPT_DIR / 'data' / 'rosalind_sseq.txt'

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
	s, t = read_fasta(DATA_FILE)

	appearances = list()
	j = 0
	for i in range(len(s)):
		if s[i] == t[j]:
			appearances.append(i + 1)
			j += 1
			if j == len(t):
				break

	print(*appearances)
