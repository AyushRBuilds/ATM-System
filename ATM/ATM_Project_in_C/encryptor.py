import sys


def encrypt(message: str, public_key: int, n: int) -> list[str]:
    lm = len(message)
    encdata = [""] * lm
    for i in range(lm):
        encdata[i] = chr((ord(message[i]) ** public_key) % n)
    return encdata


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python encryptor.py <filename>")

    filename = str(sys.argv[1])
    with open(filename, "r", encoding="utf-8") as f_security:
        security_code = f_security.read()

    public_key = 37
    n = 2117
    enc_security_code = encrypt(security_code, public_key, n)

    with open(filename, "w", encoding="utf-8") as f_security:
        for ch in enc_security_code:
            f_security.write(ch)


if __name__ == "__main__":
    main()