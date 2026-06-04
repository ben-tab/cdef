import re

pattern = r'(\w+)\s+(\w+)\(([^)]*)\)\s*\{'

def parse_functions(code):
    functions = []

    for match in re.finditer(pattern, code):
        return_type = match.group(1)
        name = match.group(2)
        params = match.group(3)

        if name == "main":
            continue

        functions.append({
            "return_type": return_type,
            "name": name,
            "params": params
        })

    return functions
