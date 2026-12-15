import hashlib
import secrets
import hmac


def hash_password(password):
    salt = secrets.token_hex(16)

    password_hash = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode('utf-8'),
        salt.encode('utf-8'),
        100000
    ).hex()

    return {
        'salt': salt,
        'password_hash': password_hash
    }


def verify_password(password, salt, password_hash):
    new_hash = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode('utf-8'),
        salt.encode('utf-8'),
        100000
    ).hex()

    return hmac.compare_digest(new_hash, password_hash)
