#!/usr/bin/python3

import sys

output_file = 'merged.txt'
with open(output_file, 'w') as outfile:
    for fname in sys.argv[1:]:
        try:
            with open(fname, 'r') as infile:
                outfile.write(infile.read() + '\n')
        except FileNotFoundError:
            print(f"File {fname} not found.")
