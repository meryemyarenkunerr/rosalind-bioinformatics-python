from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
DATA_FILE = SCRIPT_DIR / 'data' / 'rosalind_pdst.txt'

def hamming(s1: str, s2: str) -> int:
	count = 0
	for a, b in zip(s1, s2):
		if a != b:
			count += 1

	return count


if __name__ == '__main__':
	with open(DATA_FILE) as f:
		entries = f.read().strip().split('>')
	data = [''.join(e.strip().splitlines()[1:]) for e in entries if e]

	n = len(data)
	D = [[0] * n for _ in range(n)]

	for i in range(n):
		for j in range(i + 1, n):
			D[i][j] = D[j][i] = hamming(data[i], data[j]) / len(data[i])

	for row in D:
		print(*[f'{x:.5f}' for x in row])

