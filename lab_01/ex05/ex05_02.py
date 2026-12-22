
import re

# Nhap chuoi tu ban phim
chuoi = input("Nhap chuoi: ")

# Tim tat ca cac so nguyen trong chuoi
numbers = re.findall(r'-?\d+', chuoi)

# Khoi tao tong
tong_duong = 0
tong_am = 0

# Phan loai va tinh tong
for number in numbers:
    value = int(number)

    if value > 0:
        tong_duong += value
    elif value < 0:
        tong_am += value

# Hien thi ket qua
print("Gia tri duong:", tong_duong)
print("Gia tri am:", tong_am)
