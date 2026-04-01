def hex_to_bytes(hex_string: str) -> bytes:
    """Convert a hexadecimal string to a bytes object.

    Each pair of hex digits maps to one byte (00–FF → 0–255).

    >>> hex_to_bytes("48656C6C6F")
    b'Hello'
    """
    return bytes.fromhex(hex_string)


def xor_bytes(a: bytes, b: bytes) -> bytes:
    """Return the byte-wise XOR of two equal-length byte sequences.

    >>> xor_bytes(b'\\x05', b'\\x03')
    b'\\x06'
    """
    return bytes(x ^ y for x, y in zip(a, b))


def decrypt(message1_hex: str, message2_hex: str, message3_hex: str) -> str:
    """Recover the original plaintext from three intercepted messages.
    """
    b1 = hex_to_bytes(message1_hex)
    b2 = hex_to_bytes(message2_hex)
    b3 = hex_to_bytes(message3_hex)

    plaintext_bytes = xor_bytes(xor_bytes(b1, b2), b3)
    return plaintext_bytes.decode("ascii")


class XORDecryptor:
    """Pipeline wrapper: hex messages in → plaintext out."""

    def crack(self, msg1: str, msg2: str, msg3: str) -> str:
        """Decrypt three intercepted hex-encoded XOR messages."""
        return decrypt(msg1, msg2, msg3)
