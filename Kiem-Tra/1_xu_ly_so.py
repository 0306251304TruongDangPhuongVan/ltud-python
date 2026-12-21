def tach_chu_so(n):
    return n // 100, (n//10) % 10, n % 10
def dao_nguoc(n):
    tram, chuc, don_vi = tach_chu_so(n)
    return don_vi * 100 + chuc * 10 + tram
def tong_chu_so(n):
    tram, chuc, don_vi = tach_chu_so(n)
    return tram + chuc + don_vi
def la_doi_xung(n):
    return n == dao_nguoc(n)
def la_armstrong(n):
    tram, chuc, don_vi = tach_chu_so(n)
    return n == tram**3 + chuc**3 + don_vi**3
try: 
    n = int(input())
except ValueError:
    print ("Dữ liệu không hợp lệ! ")
else: 
    if 100 <= n <= 999:
     print(dao_nguoc(n))
     print(tong_chu_so(n))
     print(la_doi_xung(n))
     print(la_armstrong(n))
    else:
     print ("Dữ liệu không hợp lệ!")