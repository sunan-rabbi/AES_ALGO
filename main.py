from encryption import *
from key import key_expansion, bytes_to_matrix
from decryption import aesDecryptBlock
from new import keyGeneration


if __name__ == "__main__":

    key = "000102030405060708090A0B0C0D0E0F"
    roundKeysBytes = key_expansion(key_hex=key)

    KEYS = []
    for roundKey in roundKeysBytes:
        KEYS.append(bytes_to_matrix(roundKey))

    print(KEYS)
    print(keyGeneration(key))

        
    plaintext = b"HelloAESWorld123"  # 16 bytes
    ciphertext = aesEncryptBlock(plaintext, KEYS)
    decrypted = aesDecryptBlock(ciphertext, KEYS)
    print("Plaintext :", plaintext)
    print("Ciphertext:", ciphertext.hex())
    print("Decrypted :", decrypted)