from encryption import *
from key import key_expansion, bytes_to_matrix

keyHex = "000102030405060708090A0B0C0D0E0F"
roundKeysBytes = key_expansion(key_hex=keyHex)

KEYS = []
for roundKey in roundKeysBytes:
    KEYS.append(bytes_to_matrix(roundKey))

if __name__ == "__main__":
    plaintext = b"HelloAESWorld123"  # 16 bytes
    ciphertext = aesEncryptBlock(plaintext, KEYS)
    print("Plaintext :", plaintext)
    print("Ciphertext:", ciphertext.hex())