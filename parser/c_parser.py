import re
import hashlib

pattern = r'(\w+)\s+(\w+)\(([^)]*)\)\s*\{'

def extract_function_body(code, start_index):
    brace_count = 0
    i = start_index

    while i < len(code):

        if code[i] == '{':
            brace_count += 1
        elif code[i] == '}':
            brace_count -= 1

            if brace_count == 0:
                return code[start_index:i+1]
                
        i+=1

    return None
    
def parse_functions(code):
    functions = []

    for match in re.finditer(pattern, code):
        return_type = match.group(1)
        name = match.group(2)
        params = match.group(3)

        if name == "main":
            continue

        function_start = match.start()

        function_code = extract_function_body(code, function_start)

        functions.append({
            "return_type": return_type,
            "name": name,
            "params": params,
            "code": function_code,
            "hash": make_hash(function_code)
        })

    return functions

def make_hash(code: str):
    return hashlib.sha256(code.encode()).hexdigest()
