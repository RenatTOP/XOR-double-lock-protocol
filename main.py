"""CLI interface: reads three hex-encoded messages from stdin, prints plaintext."""

from xor_decryption import XORDecryptor


def main() -> None:
    message1 = input()
    message2 = input()
    message3 = input()

    decryptor = XORDecryptor()
    print(decryptor.crack(message1, message2, message3))


if __name__ == "__main__":
    main()
