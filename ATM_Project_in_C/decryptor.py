import sys


def decrypt(message: str, private_key: int, n: int) -> list[str]:
    lm = len(message)
    encdata = [""] * lm
    for i in range(lm):
        encdata[i] = chr((ord(message[i]) ** private_key) % n)
    return encdata


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python decryptor.py <filename>")

    filename = str(sys.argv[1])
    with open(filename, "r", encoding="utf-8") as f_security:
        enc_security_code = f_security.read()

    private_key = 109
    n = 2117
    de_enc_security_code = decrypt(enc_security_code, private_key, n)

    with open(filename, "w", encoding="utf-8") as f_security:
        for ch in de_enc_security_code:
            f_security.write(ch)


if __name__ == "__main__":
    main()