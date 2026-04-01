"""
Helpers for quick testing of the XOR double-lock protocol.

Usage:
    python helpers.py "Hello World !"

Generates random K1, K2, prints all three intercepted messages as hex,
then decrypts and verifies the result.
"""

import os
import sys


def text_to_hex(text: str) -> str:
    """Encode an ASCII string as an uppercase hex string.
    """
    return text.encode("ascii").hex().upper()


def hex_to_text(hex_string: str) -> str:
    """Decode a hex string back to ASCII text.
    """
    return bytes.fromhex(hex_string).decode("ascii")


def generate_test_messages(plaintext: str) -> tuple[str, str, str]:
    """Simulate the double-lock protocol with random keys.
    Returns (message1_hex, message2_hex, message3_hex).
    """
    m = plaintext.encode("ascii")
    k1 = os.urandom(len(m))
    k2 = os.urandom(len(m))

    msg1 = bytes(a ^ b for a, b in zip(m, k1))
    msg2 = bytes(a ^ b ^ c for a, b, c in zip(m, k1, k2))
    msg3 = bytes(a ^ b for a, b in zip(m, k2))

    return msg1.hex().upper(), msg2.hex().upper(), msg3.hex().upper()


if __name__ == "__main__":
    from xor_decryption import XORDecryptor

    text = sys.argv[1] if len(sys.argv) > 1 else "Hello World !"

    print(f"Original : {text}")
    print(f"Hex      : {text_to_hex(text)}")
    print()

    m1, m2, m3 = generate_test_messages(text)
    print(f"message1 : {m1}")
    print(f"message2 : {m2}")
    print(f"message3 : {m3}")
    print()

    result = XORDecryptor().crack(m1, m2, m3)
    print(f"Decrypted: {result}")
    assert result == text, f"FAIL: expected '{text}', got '{result}'"