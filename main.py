# Fastest run-length decoder for make.fun (Python 3.13, standard library only).
# The grader gives one test as the only file in /input and expects the answer
# in /output with the same id: input "a3b2c1\n" -> output "aaabbc\n".
# Method: turn every letter into a space and split to get the counts, delete
# the digits to get the letters, then repeat each letter its count of times.
# No regular expressions: importing re costs more CPU than the decode itself.
# Both translate passes run in C, and split() keeps multi-digit counts intact,
# so the only Python-level loop is one join over the distinct runs.
import os

name = os.listdir("/input")[0]
with open("/input/" + name, "rb") as handle:
    data = handle.read()

letters_to_space = bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)
counts = data.translate(letters_to_space).split()
letters = data.translate(None, b"0123456789\n")
answer = b"".join(bytes([letter]) * int(count) for letter, count in zip(letters, counts)) + b"\n"

with open("/output/" + name[:-3] + ".out", "wb") as handle:
    handle.write(answer)
