import math

def la_so_chinh_phuong(n):
    if n < 0:
        return False
    r = math.isqrt(n)
    return r * r == n

def la_so_nguyen(n):
    if n < 2 or n > 100:
        return False
    if n == 2 or n == 3 or n == 5 or n == 7:
        return True
    if n % 2 == 0 or n % 3 == 0 or n % 5 == 0 or n % 7 == 0:
        return False
    return True

n = int(input())
print(la_so_chinh_phuong(n))
print(la_so_nguyen(n))