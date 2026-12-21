phan_tram = lambda da_hoc, muc_tieu: min(da_hoc / muc_tieu * 100, 100)

da_hoc = int(input())
muc_tieu = int(input())
print(f"{phan_tram(da_hoc, muc_tieu):.2f}%")