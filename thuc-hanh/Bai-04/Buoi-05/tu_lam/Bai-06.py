
import random


def tao_cau_hoi(can_duoi=1, can_tren=20):
    so_thu_nhat = random.randint(can_duoi, can_tren)
    so_thu_hai = random.randint(can_duoi, can_tren)

    tong = so_thu_nhat + so_thu_hai

    return so_thu_nhat, so_thu_hai, tong


def cham_cau_tra_loi(tra_loi, dap_an, diem_dung=10):
    if tra_loi == dap_an:
        return diem_dung
    else:
        return 0

so_thu_nhat, so_thu_hai, dap_an = tao_cau_hoi(20, 50)

print(f"Tính: {so_thu_nhat} + {so_thu_hai} = ?")
tra_loi = int(input("Nhập câu trả lời: "))

diem = cham_cau_tra_loi(tra_loi, dap_an, 20)

if diem > 0:
    print("Chính xác.")
else:
    print("Chưa đúng. Đáp án là", dap_an)

print("Điểm:", diem)

