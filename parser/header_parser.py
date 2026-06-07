import re

def parse_headers(code):
    """
        Parses a generated header file and returns a map:
        {
            function_name: {
                "hash": ...,
                "block": full_text_block
            }
        }
    """

    # Matches full comment block + function declaration
    pattern = re.compile(
        r"(/\*.*?@hash\s+([a-fA-F0-9]+).*?\*/\s*"
        r"([a-zA-Z_][\w\s\*]*)\s+"
        r"([a-zA-Z_]\w*)\s*\([^)]*\)\s*;)",
        re.DOTALL
    )
    
    headers = {}

    for match in pattern.finditer(code):
        full_block = match.group(1)
        hash_value = match.group(2)
        return_type = match.group(3).strip()
        name = match.group(4)

        if name == "main":
            continue

        headers[name] = {
            "hash": hash_value,
            "block": full_block
        }

    return headers
