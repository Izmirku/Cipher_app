ALPHABET = "abcdefghijklmnopqrstuvwxyz"
    
def shift_char(ch,shift):
    if ch.islower():
        i = ALPHABET.index(ch)
        return ALPHABET[(i + shift) % 26]
    if ch.isupper():
        i = ALPHABET.index(ch.lower())
        return ALPHABET[(i + shift) % 26].upper()
    return ch

def encrypt(text,key):
    if not isinstance(key,int):
        raise ValueError("Caesar key must be an integer")
    return "".join(shift_char(ch, key) for ch in text)

def decrypt(text: str, key) -> str:
    if not isinstance(key, int):
        raise ValueError("Caesar key must be an integer")
    return "".join(shift_char(ch, -key) for ch in text)

def brute_force(text: str) -> list[tuple[int, str]]:
    """Try all 25 shifts. Returns [(shift, decrypted_text), ...]."""
    return [(s, decrypt(text, s)) for s in range(1, 26)]



if __name__ == "__main__":
    print("=== Caesar Cipher ===")

    # 1) Round-trip: safest test — no hand-computed values needed
    samples = [
        "hello",
        "Hello, World!",
        "The quick brown fox jumps over the lazy dog.",
        "abc xyz",
        "12345 !@#",
        "",
    ]
    for key in range(1, 26):
        for text in samples:
            enc = encrypt(text, key)
            dec = decrypt(enc, key)
            assert dec == text, f"round-trip failed: key={key}, text={text!r}"
    print("Round-trip tests: PASS")

    # 2) Known-value tests — verified by hand for a couple of cases
    assert encrypt("hello", 3) == "khoor", "shift 3 of 'hello'"
    assert decrypt("khoor", 3) == "hello", "decrypt of 'khoor'"
    assert encrypt("abc", 3) == "def", "shift 3 of 'abc'"
    assert encrypt("xyz", 3) == "abc", "wrap-around"
    assert encrypt("ABC", 3) == "DEF", "uppercase"
    assert encrypt("Hello!", 0) == "Hello!", "zero shift is identity"
    print("Known-value tests: PASS")

    # 3) Error handling
    try:
        encrypt("hello", "three")
    except ValueError:
        print("Key validation: PASS")
    else:
        raise AssertionError("Expected ValueError for non-int key")

    # 4) Brute force demo
    print("\n=== Brute Force on 'khoor' ===")
    for shift, text in brute_force("khoor"):
        marker = "  <-- correct" if text == "hello" else ""
        print(f"shift {shift:2d}: {text}{marker}")

    print("\nAll tests passed.")