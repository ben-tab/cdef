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

        function_hash = make_hash(normalize_c_code(function_code))
        
        functions.append({
            "return_type": return_type,
            "name": name,
            "params": params,
            "code": function_code,
            "hash": function_hash
        })

    return functions

def normalize_c_code(code: str):
    result = []

    in_string = False
    in_char = False
    escaped = False

    i = 0
    while i < len(code):
        c = code[i]

        # handle string literals
        if in_string:
            result.append(c)

            if escaped:
                escaped = False
            elif c == '\\':
                escaped = True
            elif c == '"':
                in_string = False

            i += 1
            continue

        # handle character literals
        if in_char:
            result.append(c)

            if escaped:
                escaped = False
            elif c == '\\':
                escaped = True
            elif c == "'":
                in_char = False

            i += 1
            continue

        # single-line comments
        if code[i:i+2] == "//":
            while i < len(code) and code[i] != '\n':
                i += 1
            continue

        # multi-line comments
        if code[i:i+2] == "/*":
            i += 2
            while i < len(code)-1 and code[i:i+2] != "*/":
                i += 1
            i += 2
            continue

        # start string
        if c == '"':
            in_string = True
            result.append(c)
            i += 1
            continue

        # start char
        if c == "'":
            in_char = True
            result.append(c)
            i += 1
            continue

        # remove whitespace outside strings and chars
        if not c.isspace():
            result.append(c)

        i += 1
        
    return ''.join(result)
    
def make_hash(code: str):
    return hashlib.sha256(code.encode()).hexdigest()
