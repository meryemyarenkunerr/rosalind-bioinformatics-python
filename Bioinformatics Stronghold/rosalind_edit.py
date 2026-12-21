from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
DATA_FILE = SCRIPT_DIR / 'data' / 'rosalind_edit.txt'

def edit_distance(s, t):
	n, m = len(s), len(t)
	dp = [[0] * (m + 1) for _ in range(n + 1)]

	for i in range(n + 1):
		dp[i][0] = i
	for j in range(m + 1):
		dp[0][j] = j

	for i in range(1, n + 1):
		for j in range(1, m + 1):
			cost = 0 if s[i - 1] == t[j - 1] else 1
			dp[i][j] = min(
				dp[i - 1][j] + 1,			# delete
				dp[i][j - 1] + 1,			# add
				dp[i - 1][j - 1] + cost,	# match/change
			)

	return dp[n][m]


if __name__ == '__main__':
	with open(DATA_FILE) as f:
		entries = f.read().strip().split('>')
	s, t = [''.join(e.strip().splitlines()[1:]) for e in entries if e]

	print(edit_distance(s, t))

