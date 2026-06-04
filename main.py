import sys
import os
import requests
from parser import parse_functions
from datetime import datetime

def read_file(filename):
    with open(filename, "r") as f:
        return f.read()

if len(sys.argv) < 2:
    print("Usage: python main.py <file.c>")
    exit(1)

filename = sys.argv[1]
code = read_file(filename)

functions = parse_functions(code)

basename = os.path.splitext(os.path.basename(filename))[0]
header_filename = basename + ".h"
header_name = basename.upper() + "_H"

with open(header_filename, "w") as f:
    f.write(f"ifndef {header_name}\n")
    f.write(f"define {header_name}\n\n")

    for func in functions:
        f.write(f"/**\n * @brief ---\n")
        f.write(f" * @date {datetime.now()}\n")
        f.write(" *\n * Description\n")
        f.write(" *\n")

        raw_params = func['params'].strip()
        params = []
        if raw_params and raw_params != "void":
            params = [x.strip() for x in raw_params.split(",")]
        
        for param in params:
            param_name = param.split()[-1]
            f.write(f" * @param {param_name} desc\n")

        if func['return_type'] != 'void':
            f.write(" * @return stuff\n")
        f.write(" */\n")
        
        f.write(f"{func['return_type']} {func['name']}({func['params']});\n\n")
        
    f.write("#endif\n")
