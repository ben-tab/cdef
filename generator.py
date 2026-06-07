import os
from datetime import datetime
from ai import generate_documentation
from parser.header_parser import parse_headers

def generate_header(filename, functions):
    basename = os.path.splitext(os.path.basename(filename))[0]
    
    header_filename = basename + ".h"
    header_name = basename.upper() + "_H"
    headers = {}

    if os.path.exists(header_filename):
        with open(header_filename, "r") as f:
            headers = parse_headers(f.read())

    with open(header_filename, "w") as f:
        f.write(f"#ifndef {header_name}\n")
        f.write(f"#define {header_name}\n\n")

        output = []

        for func in functions:
            if func['name'] in headers:
                if func['hash'] == headers[func['name']]['hash']:
                    output.append(headers[func['name']]['block'])
                else:
                    output.append(generate_block(func))
            else:
                output.append(generate_block(func))

        f.write("\n".join(output))
            
        f.write("\n#endif\n")

    return header_filename

def generate_block(func):
    block = "/* @ai-generated\n *\n"
    documentation = generate_documentation(func['code'])
    brief = documentation.get("brief", "")
    params_doc = documentation.get("params", {})
    return_doc = documentation.get("return", "")
    hash_func = func['hash']

    block += f" * @brief {brief}\n"
    block += f" * @hash {hash_func}\n"
    block += f" * @date {datetime.now().date()}\n"
    block += " *\n"

    raw_params = func['params'].strip()
    params = []
    if raw_params and raw_params != "void":
        params = [x.strip() for x in raw_params.split(",")]
    
    for param in params:
        param_name = param.split()[-1].replace('*', '')
        block += f" * @param {param_name} {params_doc.get(param_name, "")}\n"

    if func['return_type'] != 'void':
        block += f" * @return {return_doc}\n"
    block += " */\n"
    
    block += f"{func['return_type']} {func['name']}({func['params']});\n\n"

    return block
