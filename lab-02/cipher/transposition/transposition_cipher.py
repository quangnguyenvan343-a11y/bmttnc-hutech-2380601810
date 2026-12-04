class TranspositionCipher:
    def __init__(self):
        pass

    def encrypt(self, text, key):
        encrypted_text = ''
        for col in range(key):
            pointer = col
            while pointer < len(text):
                encrypted_text += text[pointer]
                pointer += key
        return encrypted_text

    def decrypt(self, text, key):
        n = len(text)
        base, extra = divmod(n, key)

        # Cột c có base + 1 ký tự nếu c < extra, ngược lại có base ký tự
        columns = []
        start = 0
        for c in range(key):
            length = base + (1 if c < extra else 0)
            columns.append(text[start:start + length])
            start += length

        # Đọc lại theo từng hàng
        decrypted_text = ''
        for row in range(base + (1 if extra else 0)):
            for c in range(key):
                if row < len(columns[c]):
                    decrypted_text += columns[c][row]
        return decrypted_text