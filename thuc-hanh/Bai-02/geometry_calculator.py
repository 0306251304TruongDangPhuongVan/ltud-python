dai = float(input("Chiều dài (cm): "))
rong = float(input("Chiều rộng (cm): "))
print("Diện tích:", dai * rong, "cm²")
print("Chu vi:", 2 * (dai + rong), "cm")

pi = 3.14159
ban_kinh = float(input("Bán kính (cm): "))
dien_tich = pi * ban_kinh ** 2
print(f"{dien_tich:.2f} cm²")