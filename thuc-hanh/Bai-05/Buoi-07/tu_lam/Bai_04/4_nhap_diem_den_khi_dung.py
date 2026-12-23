dem = 0
tong = 0

while True:
    diem = float(input())

    if diem == -1:
        break

    if diem < 0 or diem > 10:
        continue

    dem += 1
    tong += diem

print(dem)

if dem > 0:
    print(f"{tong / dem:.2f}")
else:
    print("Khong co")