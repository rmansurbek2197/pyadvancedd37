class KMS:
    def __init__(self):
        self.keys = {}

    def generate_key(self, key_id):
        import secrets
        key = secrets.token_urlsafe(16)
        self.keys[key_id] = key
        return key

    def get_key(self, key_id):
        return self.keys.get(key_id)

    def delete_key(self, key_id):
        if key_id in self.keys:
            del self.keys[key_id]

    def list_keys(self):
        return list(self.keys.keys())

class Encryption:
    def __init__(self, key):
        self.key = key

    def encrypt(self, data):
        import base64
        import os
        from cryptography.fernet import Fernet
        f = Fernet(self.key)
        return f.encrypt(data.encode())

    def decrypt(self, data):
        import base64
        import os
        from cryptography.fernet import Fernet
        f = Fernet(self.key)
        return f.decrypt(data).decode()

class KMSClient:
    def __init__(self, kms):
        self.kms = kms

    def generate_data_key(self, key_id):
        key = self.kms.generate_key(key_id)
        encryption = Encryption(key)
        return encryption

    def encrypt_data(self, key_id, data):
        encryption = self.generate_data_key(key_id)
        return encryption.encrypt(data)

    def decrypt_data(self, key_id, data):
        key = self.kms.get_key(key_id)
        encryption = Encryption(key)
        return encryption.decrypt(data)

kms = KMS()
client = KMSClient(kms)

key_id = "my_key"
data = "Hello, World!"

data_key = client.generate_data_key(key_id)
encrypted_data = client.encrypt_data(key_id, data)
decrypted_data = client.decrypt_data(key_id, encrypted_data)

print(f"Key ID: {key_id}")
print(f"Data: {data}")
print(f"Encrypted Data: {encrypted_data}")
print(f"Decrypted Data: {decrypted_data}")

kms.list_keys()
kms.delete_key(key_id)
kms.list_keys()