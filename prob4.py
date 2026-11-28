#Supplied code snippet 
import hashlib

def hash_password(password):
    return hashlib.sha1(password.encode()).hexdigest()

# Problems with this code:
# SHA-1 is cryptographically broken due to collision attacks
# such as the 2017 SHAttered attack is deprecated
# see: https://nhimg.org/glossary/secure-hash-algorithm-1-sha-1/
# best practices also recommend a salt, and there is no
# way to implement a work factor


# Solution:
#   implement a strong password hashing
# OWASP provides several cheat sheets for quick identification 
# of best practices:
#https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html

#addressing imports for solution code 
import hashlib
import secrets

def hash_password(password):
    pass_bytes = password.encode('utf-8') #convert password to bytes
    algorthm = "sha256" #define the underlying hashing algo -- SHA-256
    salt = secrets.token_bytes(16) #generate rando 16 bit salt 
    iterations = 600_000 # define an iteration count of 600,000
    key_length = 32 #define an output length of 32 bytes

    #generate pass hash using PBKDF2
    hash_pass = hashlib.pbkdf2_hmac(
        pass_bytes,
        algorthm, 
        salt, 
        iterations, 
        dklen=key_length
    )
    #Encode Salt and Hash
    encoded_salt = salt.hex()
    encoded_hash = hash_pass.hex()
    #Return password storage representation
    return f"pbkdf2_sha256${iterations}${encoded_salt}${encoded_hash}"

