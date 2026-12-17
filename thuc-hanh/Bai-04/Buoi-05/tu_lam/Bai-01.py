
def tinh_diem_trung_binh(diem_1, diem_2, diem_3):
    trung_binh = (diem_1 + diem_2 + diem_3) / 3
    return trung_binh


def du_dieu_kien(diem_1, diem_2, diem_3):
    trung_binh = tinh_diem_trung_binh(diem_1, diem_2, diem_3)

    if trung_binh >= 5 and diem_1 >= 3 and diem_2 >= 3 and diem_3 >= 3:
        return True
    else:
        return False


diem_1 = float(input("Nhập điểm bài 1: "))
diem_2 = float(input("Nhập điểm bài 2: "))
diem_3 = float(input("Nhập điểm bài 3: "))

trung_binh = tinh_diem_trung_binh(diem_1, diem_2, diem_3)
ket_qua = du_dieu_kien(diem_1, diem_2, diem_3)

print(f"Điểm trung bình: {trung_binh:.2f}")

if ket_qua:
    print("Đạt")
else:
    print("Chưa đạt")
