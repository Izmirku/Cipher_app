
from . import caesar


def encrypt(text: str, key=None) -> str:
    return caesar.encrypt(text, 13)


def decrypt(text: str, key=None) -> str:
    return caesar.decrypt(text, 13)   


