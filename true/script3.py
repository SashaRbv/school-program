def is_valid(s: str) -> bool:
    if len(s) % 2:
        return False
    pairs = {'(': ')', '[': ']', '{': '}'}
    stack = []
    for ch in s:
        if ch in pairs:
            stack.append(pairs[ch])
        elif not stack or stack.pop() != ch:
            return False
    return not stack


if __name__ == "__main__":
    tests = [
        ("", True),
        ("()", True),
        ("()[]{}", True),
        ("(]", False),
        ("([)]", False),
        ("{[]}", True),
        ("((()))", True),
        ("(()", False),
        (")(", False),
        ("{[()]}", True),
    ]

    for s, expected in tests:
        result = is_valid(s)
        status = "OK" if result == expected else "FAIL"
        print(f"{status}: {s!r:12} -> {result}")