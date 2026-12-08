from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
DATA_FILE = SCRIPT_DIR / 'data' / 'rosalind_inod.txt'


if __name__ == '__main__':
	with open(DATA_FILE) as f:
		n = int(f.read().strip())

	print(n - 2)
