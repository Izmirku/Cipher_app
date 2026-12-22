def encrypt(text, key):
    key = int(key)
    if key <= 0:
        raise ValueError("Rail Fence key must be a positive integer")
    if key == 1 or key >= len(text):
        return text

    n = len(text)
    matrix = [[None] * n for _ in range(key)]

    row, d = 0, 1
    for col in range(n):
        matrix[row][col] = text[col]
        if row == key - 1:
            d = -1
        elif row == 0:
            d = 1
        row += d

    return "".join(ch for r in matrix for ch in r if ch is not None)


def decrypt(cipher, key):
    key = int(key)
    if key <= 0:
        raise ValueError("Rail Fence key must be a positive integer")
    if key == 1 or key >= len(cipher):
        return cipher

    n = len(cipher)
    rail = [['\n'] * n for _ in range(key)]

    # 1. mark zigzag pattern
    row, d = 0, 1
    for col in range(n):
        rail[row][col] = '*'
        if row == key - 1:
            d = -1
        elif row == 0:
            d = 1
        row += d

    # 2. fill marked cells row-by-row with cipher
    idx = 0
    for r in range(key):
        for c in range(n):
            if rail[r][c] == '*':
                rail[r][c] = cipher[idx]
                idx += 1

    # 3. read back along the zigzag
    result = []
    row, d = 0, 1
    for col in range(n):
        result.append(rail[row][col])
        if row == key - 1:
            d = -1
        elif row == 0:
            d = 1
        row += d

    return "".join(result)


