import os

# Fast run-length decoder.
# Input: one line of <letter><count> pairs, e.g. a3b2c1, then LF.
# Output: each letter repeated count times, then LF.
# Reads the sole .in file in MAKEFUN_INPUT_DIR (or /input) and writes
# the matching .out file in MAKEFUN_OUTPUT_DIR (or /output).
#
# Method (no re: importing it costs more than decoding):
#   1. translate() in C strips the digits, leaving the letters, and
#      maps each letter to its 0..25 index in the same pass.
#   2. translate() turns letters into spaces; split() then yields the
#      count strings, also in C.
#   3. A dict maps each common count string ("1".."99") straight to a
#      row of prebuilt runs, one per letter, so the hot loop is one
#      dict lookup and one list index per pair -- no int() parsing and
#      no bytes multiplication for the counts that dominate the tests.
#      Rarer large counts fall back to int() and multiplication.
#   4. b"".join copies each run once into the answer.

_TO_SPACE = bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)
_DIGITS_AND_LF = b"0123456789\n"
_SINGLE = [bytes([97 + i]) for i in range(26)]

# Letter byte -> 0..25 index table for translate().
_TO_INDEX = bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", bytes(range(26)))

# Count string -> [run of that length for 'a', for 'b', ..., for 'z'].
# Built by multiplying the single bytes: measurably cheaper to build
# than constructing each run from its letter code, and build time is
# paid on every run, including the one-pair test.
_RUNS = {
    str(_c).encode(): [_s * _c for _s in _SINGLE]
    for _c in range(1, 100)
}
_get_run = _RUNS.get


def decode(data):
    letters = data.translate(_TO_INDEX, _DIGITS_AND_LF)
    counts = data.translate(_TO_SPACE).split()
    parts = [
        row[letter] if (row := _get_run(count)) is not None
        else _SINGLE[letter] * int(count)
        for letter, count in zip(letters, counts)
    ]
    parts.append(b"\n")
    return b"".join(parts)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = [n for n in os.listdir(in_dir) if n.endswith(".in")][0]
    with open(in_dir + "/" + name, "rb") as f:
        data = f.read()
    with open(out_dir + "/" + name[:-3] + ".out", "wb") as f:
        f.write(decode(data))


main()
