def tinh_tien(so_luong, don_gia=10000):
    return so_luong * don_gia

so_luong = int(input())
don_gia = int(input())
tien_hang = tinh_tien(so_luong, don_gia)
print(tien_hang)