n = int(input())
x = int(input())
lon_nhat = nho_nhat = x
for i in range(n - 1):
    x = int(input())
    if x > lon_nhat:
        lon_nhat = x
    if x < nho_nhat:
        nho_nhat = x
print(lon_nhat)
print(nho_nhat)