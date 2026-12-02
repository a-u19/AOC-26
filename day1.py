"""
day1.py Created by Uthayathasan Arjun SF1-UK-F-4 (q659406)
Created on 02/12/2026 at 08:19
"""
from timeit import default_timer as timer
start = timer()
from open_txt import open_txt_file
test = False

d = {}

inp = open_txt_file('day1.txt') if not test else open_txt_file('day1_test.txt')
for (val) in inp:
	val = int(val)
	if val in d:
		d[val] += 1
	else:
		d[val] = 1

d_sorted = sorted(d.items(), key=lambda x: x[1], reverse=True)
res = 1
print(f"Answer to part one is {res * d_sorted[0][0] * d_sorted[1][0] * d_sorted[2][0]}")
print(f"Time taken: {timer() - start} seconds")

print(f"Answer to part two is {res * d_sorted[-1][0] * d_sorted[-2][0] * d_sorted[-3][0]}")
print(f"Time taken: {timer() - start} seconds")