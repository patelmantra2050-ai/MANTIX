import hashlib

def hash_generator():

    print("\n========== MANTIX HASH GENERATOR ==========")

    text = input("Enter Text: ")

    if not text:
        print("Error: Empty input!")
        return

    md5_hash = hashlib.md5(
        text.encode()
    ).hexdigest()

    sha1_hash = hashlib.sha1(
        text.encode()
    ).hexdigest()

    sha256_hash = hashlib.sha256(
        text.encode()
    ).hexdigest()

    sha512_hash = hashlib.sha512(
        text.encode()
    ).hexdigest()

    print("\nMD5    :", md5_hash)
    print("SHA1   :", sha1_hash)
    print("SHA256 :", sha256_hash)
    print("SHA512 :", sha512_hash)

    print("\nHash Generation Completed!")
