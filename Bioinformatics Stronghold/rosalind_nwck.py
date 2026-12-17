from pathlib import Path
import re
from collections import defaultdict, deque
from itertools import count

SCRIPT_DIR = Path(__file__).resolve().parent
DATA_FILE = SCRIPT_DIR / 'data' / 'rosalind_nwck.txt'

SPECIAL = ['(', ')', ',', ';']

def parse_newick(newick):
	adj = defaultdict(set)
	ids = count()

	def link(a, b):
		adj[a].add(b)
		adj[b].add(a)

	tokens = re.findall(r'[(),;]|[^(),;\s]+', newick)
	stack = [[]]
	i = 0
	while i < len(tokens):
		t = tokens[i]
		if t == '(':
			stack.append([])
		elif t == ')':
			children = stack.pop()
			name = None
			if i + 1 < len(tokens) and tokens[i + 1] not in SPECIAL:
				name = tokens[i + 1]
				i += 1
			node = name if name else f'#{next(ids)}'
			for c in children:
				link(node, c)
			stack[-1].append(node)
		elif t == ';':
			break
		elif t != ',':
			stack[-1].append(t)
		i += 1
	return adj

def distance(adj, x, y):
	if x == y:
		return 0

	seen = {x}
	queue = deque([(x, 0)])
	while queue:
		node, d = queue.popleft()
		for nb in adj[node]:
			if nb == y:
				return d + 1
			if nb not in seen:
				seen.add(nb)
				queue.append((nb, d + 1))


if __name__ == '__main__':
	with open(DATA_FILE) as f:
		blocks = f.read().strip().split('\n\n')

	results = []
	for block in blocks:
		newick, pair = block.strip().splitlines()
		x, y = pair.split()
		results.append(distance(parse_newick(newick.strip()), x, y))

	print(*results)