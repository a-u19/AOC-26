"""
open_txt.py Created by Uthayathasan Arjun SF1-UK-F-4 (q659406)
Created on 02/12/2026 at 08:18
"""
def open_txt_file(path):
	"""Opens a text file and returns its contents as a string. Returns None if the file can't be read."""
	try:
		with open(path, "r", encoding="utf-8") as f:
			return f.read().strip().splitlines()
	except OSError:
		return None