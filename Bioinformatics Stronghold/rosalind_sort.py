from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
DATA_FILE = SCRIPT_DIR / 'data' / 'rosalind_sort.txt'

def neighbors(p):
	n = len(p)
	for i in range(n):
		for j in range(i + 1, n):
			yield i, j, p[:i] + p[i:j + 1][::-1] + p[j + 1:]

def expand(frontier, visited):
	new_frontier = set()
	for p in frontier:
		for i, j, q in neighbors(p):
			if q not in visited:
				visited[q] = (p, i, j)
				new_frontier.add(q)
	return new_frontier

def walk(visited, node):
	moves = []
	while visited[node] is not None:
		parent, i, j = visited[node]
		moves.append((i, j))
		node = parent
	return moves

def sort_by_reversals(start, target):
	label = {v: i + 1 for i, v in enumerate(target)}
	start = tuple(label[x] for x in start)
	goal = tuple(range(1, len(start) + 1))

	if start == goal:
		return []

	visited_a, visited_b = {start: None}, {goal: None}
	frontier_a, frontier_b = {start}, {goal}

	while True:
		if len(frontier_a) <= len(frontier_b):
			frontier_a = expand(frontier_a, visited_a)
		else:
			frontier_b = expand(frontier_b, visited_b)

		common = visited_a.keys() & visited_b.keys()
		if common:
			meet = next(iter(common))
			break

	path_a = walk(visited_a, meet)[::-1]
	path_b = walk(visited_b, meet)
	return [(i + 1, j + 1) for i, j in path_a + path_b]


if __name__ == '__main__':
	with open(DATA_FILE) as f:
		a = list(map(int, f.readline().split()))
		b = list(map(int, f.readline().split()))

	moves = sort_by_reversals(a, b)
	print(len(moves))
	for j, k in moves:
		print(j, k)