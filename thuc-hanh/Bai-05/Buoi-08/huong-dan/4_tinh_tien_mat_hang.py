def tien_mat_hang(cap):
    so_luong, don_gia = cap
    return so_luong * don_gia

tong = 0
cac_cap = zip((2, 3, 1), (5000, 10000, 20000))
cac_khoan_tien = map(tien_mat_hang, cac_cap)
for stt, tien in enumerate(cac_khoan_tien, start=1):
    print(stt, tien)
    tong += tien
print(tong)