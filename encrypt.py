import base64
try:
    from Cryptodome.Cipher import AES
    from Cryptodome.Util.Padding import pad, unpad
    from Cryptodome.Random import get_random_bytes
    from Cryptodome.PublicKey import RSA
except ImportError:
    from Crypto.Cipher import AES
    from Crypto.Util.Padding import pad, unpad
    from Crypto.Random import get_random_bytes
    from Crypto.PublicKey import RSA

class SecureMessenger:
    def __init__(self, secret_key):
        
        self.key = secret_key.encode('utf-8').ljust(32)[:32]

    def encrypt(self, message):
        """Encrypts a string message into a secure format."""
        
        cipher = AES.new(self.key, AES.MODE_CBC)
        iv = cipher.iv
        
        
        bytes_message = message.encode('utf-8')
        encrypted_bytes = cipher.encrypt(pad(bytes_message, AES.block_size))
        
        
        return base64.b64encode(iv + encrypted_bytes).decode('utf-8')

    def decrypt(self, encrypted_data):
        """Decrypts the secure format back into the original string."""
        raw_data = base64.b64decode(encrypted_data)
        
      
        iv = raw_data[:16]
        ciphertext = raw_data[16:]
        
        cipher = AES.new(self.key, AES.MODE_CBC, iv)
        decrypted_bytes = unpad(cipher.decrypt(ciphertext), AES.block_size)
        
        return decrypted_bytes.decode('utf-8')




shared_key = "my_super_secret_password"
app = SecureMessenger(shared_key)


original_msg = input("Enter your Message:- ")
print(f"Original Message: {original_msg}")

encrypted_msg = app.encrypt(original_msg)
print(f"\nEncrypted Message (what travels over the net):\n{encrypted_msg}")


decrypted_msg = app.decrypt(encrypted_msg)
print(f"\nDecrypted Result: {decrypted_msg}")