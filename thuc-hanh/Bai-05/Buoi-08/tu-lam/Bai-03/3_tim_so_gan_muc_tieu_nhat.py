m = int(input("Nhap m: "))
m = int(input("Nhap n: "))

so_gan_nhat = int(input("Nhap so: "))
khoang_cach = abs(so_gan_nhat - m)

for i in range(n - 1):
    x = int(input("Nhap so: "))

    if abs(x-m) < khoang_cach:
        so_gan_nhat = x
        khoang_cach = abs (x-m)

print(so_gan_nhat)
print(khoang_cach)