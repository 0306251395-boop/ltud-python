try:
    Thanh_vien = input("co phai thanh vien? ")
    Da_tra_phi = input("da tra phi? ")
    Quan_tri_vien = input("Co phai quan tri vien? ")
    if(Da_tra_phi == "True" or Da_tra_phi == "True") and (Thanh_vien == "True" or Thanh_vien == "False") and (Quan_tri_vien == "True" or Quan_tri_vien == "False"):
        print("Truy cap duoc phep")
    else:
        print("Khong duoc phep truy cap")
except ValueError:
    print("Du lieu khong hop le")
