ALPHABET = "abcdefghijklmnopqrstuvwxyz"


def validate_key(key: str) -> str:
    if not isinstance(key, str):
        raise ValueError("Vigenère key must be a string")
    cleaned = "".join(c for c in key.lower() if c.isalpha())
    if not cleaned:
        raise ValueError("Key must contain at least one letter")
    return cleaned


def _transform(text, key, direction):
    key = validate_key(key)
    out, key_i = [], 0
    for ch in text:
        if ch.isalpha():
            base = ALPHABET.index(ch.lower())
            k = ALPHABET.index(key[key_i])
            shifted = ALPHABET[(base + direction * k) % 26]
            out.append(shifted.upper() if ch.isupper() else shifted)
            key_i = (key_i + 1) % len(key)
        else:
            out.append(ch)
    return "".join(out)


def encrypt(text, key):
    return _transform(text, key, +1)


def decrypt(text, key):
    return _transform(text, key, -1)


