import re

with open("sample.c", "r") as f:
    code = f.read()

pattern = r'(\w+)\s+(\w+)\(([^)]*)\)\s*\{'

matches = re.finditer(pattern, code, re.DOTALL)

for match in matches:
    if match.group(2) == "main":
        continue

    return_type = match.group(1)
    function_name = match.group(2)
    params = match.group(3)
    
    print(f"Return type: {return_type}")
    print(f"Function: {function_name}")
    print(f"Parameters: {params}")
    print()
