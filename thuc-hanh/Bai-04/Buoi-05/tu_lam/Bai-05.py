
import random


def may_chon():
    return random.choice(["keo", "bua", "bao"])


def xac_dinh_ket_qua(nguoi, may):
    if nguoi == may:
        return "Hòa"
    elif nguoi == "keo" and may == "bua":
        return "Thua"
    elif nguoi == "bua" and may == "bao":
        return "Thua"
    elif nguoi == "bao" and may == "keo":
        return "Thua"
    else:
        return "Thắng"


nguoi = input("Nhập lựa chọn (keo, bua, bao): ")

if nguoi != "keo" and nguoi != "bua" and nguoi != "bao":
    print("Không hợp lệ")
else:
    may = may_chon()

    ket_qua = xac_dinh_ket_qua(nguoi, may)

    print("Máy chọn:", may)
    print("Kết quả:", ket_qua)
