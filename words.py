import numpy as np

def num_letters(num_rows, num_cols):
    return num_cols*2 + num_rows * 2 -4
assert num_letters(3, 4) == 10
assert num_letters(4, 4) == 12
assert num_letters(6, 4) == 16
assert num_letters(4, 3) == 10
print("Checking assertions.")

data = np.loadtxt("loop4.csv", delimiter=",", dtype=str, encoding='utf8')
words = []

rows, columns = data.shape

for c in range(columns):
    if data[0, c] != "":
        words.append(data[0, c])

for r in range(1, rows):
    if data[r, columns-1] != "":
        words.append(data[r, columns-1])

for c in range(columns-2, -1, -1):
    if data[rows-1, c] != "":
        words.append(data[rows-1, c])

for r in range(rows-2, 0, -1):
    if data[r, 0] != "":
        words.append(data[r, 0])

print(words)

assert len(words) == num_letters(rows, columns)


