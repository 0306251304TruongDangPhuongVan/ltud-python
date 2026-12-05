so_nhan = int(input("Số nhãn: "))
don_gia = float(input("Đơn giá (nghìn đồng): "))
print("Tổng:", so_nhan * don_gia, "nghìn đồng")

vnd = float(input("Số tiền VND: "))
ty_gia = float(input("VND cho 1 USD: "))
usd = vnd / ty_gia
print(f"{usd:.2f} USD")