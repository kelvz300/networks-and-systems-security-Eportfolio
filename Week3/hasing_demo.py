import hashlib

password = input("Enter a password: ")

md5_hash = hashlib.md5(
    password.encode()
).hexdigest()

sha256_hash = hashlib.sha256(
    password.encode()
).hexdigest()

print("MD5:")
print(md5_hash)

print("\nSHA-256:")
print(sha256_hash)
