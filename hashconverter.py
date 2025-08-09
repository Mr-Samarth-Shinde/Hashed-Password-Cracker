import hashlib
password = "6369"
hash_object = hashlib.sha256(password.encode())
print(hash_object.hexdigest())
