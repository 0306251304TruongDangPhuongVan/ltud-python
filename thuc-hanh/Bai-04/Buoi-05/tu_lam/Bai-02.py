
def tinh_gia_ve(tuoi, gia_goc=80000):
    if tuoi < 12:
        return gia_goc * 0.5
    elif tuoi >= 60:
        return gia_goc * 0.7
    else:
        return gia_goc


tuoi = int(input("Nhập tuổi: "))

gia_ve_mac_dinh = tinh_gia_ve(tuoi)

gia_goc_moi = int(input("Nhập giá gốc mới: "))

gia_ve_moi = tinh_gia_ve(gia_goc=gia_goc_moi, tuoi=tuoi)

print("Giá vé mặc định:", int(gia_ve_mac_dinh))
print("Giá vé theo giá gốc mới:", int(gia_ve_moi))
