def private_key(public_key: int, p: int, q: int, n: int) -> int:
    phi = (p - 1) * (q - 1)
    for i in range(1, phi):
        if (public_key * i) % phi == 1:
            return i
    return -1


def main() -> None:
    print("Enter the public key: \n")
    public_key = int(input())
    print("Enter the number n: \n")
    n = int(input())
    print("Enter the prime factors p and q: \n")
    p = int(input())
    q = int(input())
    print("The private key for the given data is: ", private_key(public_key, p, q, n), "\n")


if __name__ == "__main__":
    main()
                