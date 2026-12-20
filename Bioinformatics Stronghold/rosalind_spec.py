from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
DATA_FILE = SCRIPT_DIR / 'data' / 'rosalind_spec.txt'

MMT = {
	'A': 71.03711,
	'C': 103.00919,
	'D': 115.02694,
	'E': 129.04259,
	'F': 147.06841,
	'G': 57.02146,
	'H': 137.05891,
	'I': 113.08406,
	'K': 128.09496,
	'L': 113.08406,
	'M': 131.04049,
	'N': 114.04293,
	'P': 97.05276,
	'Q': 128.05858,
	'R': 156.10111,
	'S': 87.03203,
	'T': 101.04768,
	'V': 99.06841,
	'W': 186.07931,
	'Y': 163.06333,
}


if __name__ == '__main__':
	with open(DATA_FILE) as f:
		L = [float(num) for num in f.read().strip().split('\n')]

	result = ''
	for i in range(len(L) - 1, 0, -1):
		weight = round(L[i] - L[i - 1], 4)
		for c, val in MMT.items():
			if round(val, 4) == weight:
				result += c
				break
	print(result[::-1])