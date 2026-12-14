thanh_vien = input()
da_tra_phi = input()
quan_tri = input()

if thanh_vien not in ["True", "False"] or da_tra_phi not in ["True", "False"] or quan_tri not in ["True", "False"]:
    print("Dữ liệu không hợp lệ")

else:
    thanh_vien = thanh_vien == "True"
    da_tra_phi = da_tra_phi == "True"
    quan_tri = quan_tri == "True"

    if (thanh_vien and da_tra_phi) or quan_tri:
        print("Truy cập được phép")
    else:
        print("Không được phép truy cập")