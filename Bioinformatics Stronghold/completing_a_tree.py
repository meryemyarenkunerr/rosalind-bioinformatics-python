from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
DATA_FILE = SCRIPT_DIR / 'data' / 'rosalind_tree.txt'


if __name__ == '__main__':
	with open(DATA_FILE) as f:
		n = int(f.readline().strip())

		adjacency_list = list()
		edge = set(map(int, f.readline().strip().split()))
		while edge:
			adjacency_list.append(edge)
			edge = set(map(int, f.readline().strip().split()))

	print((n - 1) - len(adjacency_list))