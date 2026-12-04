class PlayFairCipher:
    def __init__(self):
        pass

    def create_playfair_matrix(self, key):
        key = key.replace("J", "I")  # Chuyển "J" thành "I" trong khóa
        key = key.upper()

        # Bỏ ký tự trùng trong khóa, giữ nguyên thứ tự
        key_letters = []
        for letter in key:
            if letter.isalpha() and letter not in key_letters:
                key_letters.append(letter)

        alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
        remaining_letters = [
            letter for letter in alphabet if letter not in key_letters]

        matrix = key_letters + remaining_letters
        matrix = matrix[:25]

        playfair_matrix = [matrix[i:i + 5] for i in range(0, len(matrix), 5)]
        return playfair_matrix

    def find_letter_coords(self, matrix, letter):
        for row in range(len(matrix)):
            for col in range(len(matrix[row])):
                if matrix[row][col] == letter:
                    return row, col

    def playfair_encrypt(self, plain_text, matrix):
        # Chuyển "J" thành "I" trong văn bản đầu vào
        plain_text = plain_text.upper().replace("J", "I")
        plain_text = "".join(c for c in plain_text if c.isalpha())

        # Chia thành các cặp; chèn "X" giữa hai ký tự giống nhau
        pairs = []
        i = 0
        while i < len(plain_text):
            a = plain_text[i]
            if i + 1 < len(plain_text):
                b = plain_text[i + 1]
                if a == b:
                    pairs.append(a + "X")
                    i += 1
                else:
                    pairs.append(a + b)
                    i += 2
            else:
                pairs.append(a + "X")  # Số ký tự lẻ thì thêm "X"
                i += 1

        encrypted_text = ""
        for pair in pairs:
            row1, col1 = self.find_letter_coords(matrix, pair[0])
            row2, col2 = self.find_letter_coords(matrix, pair[1])
            if row1 == row2:
                encrypted_text += matrix[row1][(col1 + 1) % 5] + matrix[row2][(col2 + 1) % 5]
            elif col1 == col2:
                encrypted_text += matrix[(row1 + 1) % 5][col1] + matrix[(row2 + 1) % 5][col2]
            else:
                encrypted_text += matrix[row1][col2] + matrix[row2][col1]
        return encrypted_text

    def playfair_decrypt(self, cipher_text, matrix):
        cipher_text = cipher_text.upper()
        decrypted_text = ""

        for i in range(0, len(cipher_text) - 1, 2):
            row1, col1 = self.find_letter_coords(matrix, cipher_text[i])
            row2, col2 = self.find_letter_coords(matrix, cipher_text[i + 1])
            if row1 == row2:
                decrypted_text += matrix[row1][(col1 - 1) % 5] + matrix[row2][(col2 - 1) % 5]
            elif col1 == col2:
                decrypted_text += matrix[(row1 - 1) % 5][col1] + matrix[(row2 - 1) % 5][col2]
            else:
                decrypted_text += matrix[row1][col2] + matrix[row2][col1]

        # Loại bỏ ký tự "X" đã chèn giữa hai ký tự giống nhau
        banro = ""
        for i, ch in enumerate(decrypted_text):
            if (ch == "X" and 0 < i < len(decrypted_text) - 1
                    and decrypted_text[i - 1] == decrypted_text[i + 1]):
                continue
            banro += ch

        # Loại bỏ "X" ở cuối nếu là ký tự được thêm vào
        if banro.endswith("X"):
            banro = banro[:-1]
        return banro