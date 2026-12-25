import math

SUC_CHUA_MAC_DINH = 6

def tinh_dong_goi(so_banh, suc_chua=SUC_CHUA_MAC_DINH):
    if so_banh == 0:
        return 0, 0
    so_hop = math.ceil(so_banh / suc_chua)
    cho_trong = so_hop * suc_chua - so_banh
    return so_hop, cho_trong

if __name__ == "__main__":
    hop, trong = tinh_dong_goi(14)
    print(hop)
    print(trong)