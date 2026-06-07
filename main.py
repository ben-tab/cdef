import sys
import requests
from parser.c_parser import parse_functions
from generator import generate_header

def read_file(filename):
    with open(filename, "r") as f:
        return f.read()

if len(sys.argv) < 2:
    print("Usage: python main.py <file.c>")
    exit(1)

filename = sys.argv[1]
code = read_file(filename)

functions = parse_functions(code)

header_file = generate_header(filename, functions)

print(f"Generated {header_file}")
