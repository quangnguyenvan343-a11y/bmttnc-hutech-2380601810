import math

def left_rotate(value, shift):
    return ((value << shift) | (value >> (32 - shift))) & 0xFFFFFFFF


def md5(message):
    # Khoi tao cac bien ban dau
    a0 = 0x67452301
    b0 = 0xEFCDAB89
    c0 = 0x98BADCFE
    d0 = 0x10325476

    # Tao cac hang so K
    K = [int(abs(math.sin(i + 1)) * (2 ** 32)) for i in range(64)]

    # Cac gia tri dich bit
    s = (
        [7, 12, 17, 22] * 4
        + [5, 9, 14, 20] * 4
        + [4, 11, 16, 23] * 4
        + [6, 10, 15, 21] * 4
    )

    # Tien xu ly chuoi van ban
    original_length = len(message)
    message = bytearray(message, encoding='utf-8')
    message.append(0x80)

    while len(message) % 64 != 56:
        message.append(0)

    message += (original_length * 8).to_bytes(8, 'little')

    # Chia chuoi thanh cac block 512-bit
    for i in range(0, len(message), 64):
        block = message[i:i + 64]

        words = [
            int.from_bytes(block[j:j + 4], 'little')
            for j in range(0, 64, 4)
        ]

        a, b, c, d = a0, b0, c0, d0

        # Vong lap chinh cua thuat toan MD5
        for j in range(64):
            if j < 16:
                f = (b & c) | (~b & d)
                g = j
            elif j < 32:
                f = (d & b) | (~d & c)
                g = (5 * j + 1) % 16
            elif j < 48:
                f = b ^ c ^ d
                g = (3 * j + 5) % 16
            else:
                f = c ^ (b | (~d))
                g = (7 * j) % 16

            temp = d
            d = c
            c = b

            b = (
                b + left_rotate(
                    (a + f + K[j] + words[g]) & 0xFFFFFFFF,
                    s[j]
                )
            ) & 0xFFFFFFFF

            a = temp

        a0 = (a0 + a) & 0xFFFFFFFF
        b0 = (b0 + b) & 0xFFFFFFFF
        c0 = (c0 + c) & 0xFFFFFFFF
        d0 = (d0 + d) & 0xFFFFFFFF

    return '{:08x}{:08x}{:08x}{:08x}'.format(
        a0, b0, c0, d0
    )


input_string = input("Nhập chuỗi cần băm: ")
md5_hash = md5(input_string)

print("Mã băm MD5 của chuỗi '{}': {}".format(
    input_string, md5_hash
))
