# hashing.py

import hashlib

def hash_md5(password):
    """
    Menghasilkan hash MD5
    """
    return hashlib.md5(password.encode()).hexdigest()


def hash_sha256(password):
    """
    Menghasilkan hash SHA-256
    """
    return hashlib.sha256(password.encode()).hexdigest()