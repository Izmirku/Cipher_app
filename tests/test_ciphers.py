"""
Test suite for the ciphers package.

Run from Cipher_app/ with:
    python3 -m unittest discover tests -v
"""

import unittest

from ciphers import atbash, caesar, railfence, rot13, vigenere


# ---------------------------------------------------------------- Caesar


class TestCaesar(unittest.TestCase):

    def test_known_values(self):
        self.assertEqual(caesar.encrypt("hello", 3), "khoor")
        self.assertEqual(caesar.decrypt("khoor", 3), "hello")
        self.assertEqual(caesar.encrypt("abc", 3), "def")
        self.assertEqual(caesar.encrypt("xyz", 3), "abc")     # wrap-around
        self.assertEqual(caesar.encrypt("ABC", 3), "DEF")
        self.assertEqual(caesar.encrypt("Hello!", 0), "Hello!")

    def test_round_trip(self):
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
                with self.subTest(key=key, text=text):
                    enc = caesar.encrypt(text, key)
                    self.assertEqual(caesar.decrypt(enc, key), text)

    def test_non_letters_preserved(self):
        text = "123!? ,.@#"
        self.assertEqual(caesar.encrypt(text, 5), text)

    def test_rejects_non_int_key(self):
        with self.assertRaises(ValueError):
            caesar.encrypt("hello", "three")
        with self.assertRaises(ValueError):
            caesar.decrypt("hello", 3.5)

    def test_brute_force_finds_plaintext(self):
        cipher = caesar.encrypt("hello", 7)
        hits = [t for _, t in caesar.brute_force(cipher) if t == "hello"]
        self.assertEqual(hits, ["hello"])


# ---------------------------------------------------------------- Atbash


class TestAtbash(unittest.TestCase):

    def test_known_values(self):
        self.assertEqual(atbash.encrypt("hello"), "svool")
        self.assertEqual(atbash.encrypt("abc"), "zyx")
        self.assertEqual(atbash.encrypt("ABC"), "ZYX")
        self.assertEqual(atbash.encrypt("Hello, World!"), "Svool, Dliow!")

    def test_is_self_inverse(self):
        for text in ["hello", "Hello, World!", "", "123!"]:
            with self.subTest(text=text):
                self.assertEqual(atbash.decrypt(atbash.encrypt(text)), text)

    def test_non_letters_preserved(self):
        text = "123!? ,.@#"
        self.assertEqual(atbash.encrypt(text), text)


# ---------------------------------------------------------------- ROT13


class TestRot13(unittest.TestCase):

    def test_known_values(self):
        self.assertEqual(rot13.encrypt("chat"), "pung")
        self.assertEqual(rot13.encrypt("Hello"), "Uryyb")
        self.assertEqual(rot13.decrypt("Uryyb"), "Hello")

    def test_is_self_inverse(self):
        for text in ["hello", "Hello, World!", "", "123!"]:
            with self.subTest(text=text):
                self.assertEqual(rot13.decrypt(rot13.encrypt(text)), text)

    def test_matches_caesar_13(self):
        for text in ["hello", "Hello, World!", "The quick brown fox."]:
            with self.subTest(text=text):
                self.assertEqual(rot13.encrypt(text), caesar.encrypt(text, 13))


# ---------------------------------------------------------------- Vigenère


class TestVigenere(unittest.TestCase):

    def test_textbook_vector(self):
        # Classic Wikipedia example
        self.assertEqual(
            vigenere.encrypt("ATTACKATDAWN", "LEMON"),
            "LXFOPVEFRNHR",
        )
        self.assertEqual(
            vigenere.decrypt("LXFOPVEFRNHR", "LEMON"),
            "ATTACKATDAWN",
        )

    def test_round_trip(self):
        samples = [
            "hello",
            "Hello, World!",
            "The quick brown fox jumps over the lazy dog.",
            "12345 !@#",
            "",
        ]
        for key in ["a", "key", "lemon", "SuperSecret"]:
            for text in samples:
                with self.subTest(key=key, text=text):
                    enc = vigenere.encrypt(text, key)
                    self.assertEqual(vigenere.decrypt(enc, key), text)

    def test_case_preserved(self):
        enc = vigenere.encrypt("HeLLo", "key")
        # Same letters as lowercase encrypt, just different case
        self.assertEqual(enc.lower(), vigenere.encrypt("hello", "key"))

    def test_key_normalization(self):
        # Non-letters in key are stripped; case is ignored
        a = vigenere.encrypt("hello", "KEY")
        b = vigenere.encrypt("hello", "k-e-y!")
        self.assertEqual(a, b)

    def test_rejects_bad_keys(self):
        with self.assertRaises(ValueError):
            vigenere.encrypt("hi", "")       # empty
        with self.assertRaises(ValueError):
            vigenere.encrypt("hi", "123")    # no letters
        with self.assertRaises(ValueError):
            vigenere.encrypt("hi", 42)       # not a string


# ---------------------------------------------------------------- Rail Fence
  

class TestRailFence(unittest.TestCase):
     def test_keeps_asterisks(self):
        text = "a*b*cdef"
        encrypted = railfence.encrypt(text, 3)
        self.assertEqual(len(encrypted), len(text))
        self.assertEqual(railfence.decrypt(encrypted, 3), text)

    def test_known_values(self):
        self.assertEqual(railfence.encrypt("HELLOWORLD", 3), "HOLELWRDLO")
        self.assertEqual(railfence.decrypt("HOLELWRDLO", 3), "HELLOWORLD")

    def test_round_trip(self):
        samples = [
            "hello",
            "Hello, World!",
            "The quick brown fox jumps over the lazy dog.",
            "a",
            "ab",
            "",
        ]
        for text in samples:
            for key in range(1, 8):
                with self.subTest(text=text, key=key):
                    enc = railfence.encrypt(text, key)
                    self.assertEqual(railfence.decrypt(enc, key), text)

    def test_key_one_is_identity(self):
        for text in ["hello", "Hello, World!", ""]:
            with self.subTest(text=text):
                self.assertEqual(railfence.encrypt(text, 1), text)

    def test_key_larger_than_text_is_identity(self):
        self.assertEqual(railfence.encrypt("hi", 5), "hi")
        self.assertEqual(railfence.decrypt("hi", 5), "hi")

    def test_rejects_bad_key(self):
        with self.assertRaises(ValueError):
            railfence.encrypt("hello", 0)
        with self.assertRaises(ValueError):
            railfence.encrypt("hello", -3)


# ---------------------------------------------------------------- Cross-cipher sanity


class TestAllCiphers(unittest.TestCase):
    """Every cipher must round-trip on the same sample inputs."""

    SAMPLES = [
        "hello",
        "Hello, World!",
        "The quick brown fox.",
        "",
    ]

    def test_all_round_trip(self):
        cases = [
            (caesar, 5),
            (caesar, 20),
            (atbash, None),
            (rot13, None),
            (vigenere, "key"),
            (railfence, 3),
            (railfence, 5),
        ]
        for module, key in cases:
            for text in self.SAMPLES:
                with self.subTest(module=module.__name__, key=key, text=text):
                    enc = module.encrypt(text, key)
                    dec = module.decrypt(enc, key)
                    self.assertEqual(dec, text)


if __name__ == "__main__":
    unittest.main(verbosity=2)
