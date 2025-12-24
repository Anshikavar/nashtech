#!/usr/bin/python3

import sys

file_path = sys.argv[1]
with open(file_path, 'r') as f:
    print(f.read())

