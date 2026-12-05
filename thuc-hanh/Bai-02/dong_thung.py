so_vo = int(input("Số quyển vở: "))
suc_chua = int(input("Sức chứa mỗi thùng: "))
thung_day = so_vo // suc_chua
vo_le = so_vo % suc_chua
print(thung_day, vo_le, vo_le > 0)