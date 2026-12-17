
def phan_tich_lo_hang(tong_so, so_loi):
    so_dat = tong_so - so_loi
    ty_le_loi = so_loi / tong_so * 100

    if ty_le_loi <= 5:
        dat_yeu_cau = True
    else:
        dat_yeu_cau = False

    return so_dat, ty_le_loi, dat_yeu_cau


tong_so = int(input("Nhập tổng số sản phẩm: "))
so_loi = int(input("Nhập số sản phẩm lỗi: "))

so_dat, ty_le_loi, dat_yeu_cau = phan_tich_lo_hang(tong_so, so_loi)

print("Số sản phẩm đạt:", so_dat)
print(f"Tỷ lệ lỗi: {ty_le_loi:.2f}%")

if dat_yeu_cau:
    print("Đạt yêu cầu")
else:
    print("Không đạt yêu cầu")
