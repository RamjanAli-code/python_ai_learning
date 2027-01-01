import re
import os
import hashlib
import hmac

def check_password_strength(password):
   
    score = 0
    if len(password) >= 12:
        score += 1
    if re.search(r'[A-Z]', password):
        score += 1
    if re.search(r'[a-z]', password):
        score += 1
    if re.search(r'\d', password):
        score += 1
    if re.search(r'[^A-Za-z0-9]', password): 
        score += 1
    if score < 2:
        return "Weak"
    elif score < 4:
        return "Moderate"
    else:
        return "Strong"

def hash_password(password):
    salt = os.urandom(16)
    password_hash=hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        600000
    )
    return  salt,password_hash

def verify_password(password, salt, stored_hash):
    new_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        600000
    )
    return hmac.compare_digest(new_hash, stored_hash)

print("Welcome to the Secure Password Toolkit")
password = input("Enter a password to check its strength: ")
strength = check_password_strength(password)
print(f"The strength of the password is: {strength}")
if strength != "Weak":
    salt,stored_hash = hash_password(password)
    print("Password has been hashed and stored securely.")
    test_password = input("Re-enter the password to verify: ")
    if verify_password(test_password, salt, stored_hash):
        print("Password verification successful.")
    else:
        print("Password verification failed.")
else:
    print("Please choose a stronger password.")