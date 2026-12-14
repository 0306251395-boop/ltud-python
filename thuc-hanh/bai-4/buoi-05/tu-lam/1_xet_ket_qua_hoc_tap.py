diem1 = float(input("Nhap diem1: "))
diem2 = float(input("Nhap diem2: "))
diem3 = float(input("Nhap diem3: "))
def tinh_diem_trung_binh(diem1, diem2, diem3):
    return (diem1 + diem2 + diem3) / 3

def du_dieu_kien(diem1 , diem2, diem3):
    dtb = (diem1 + diem2 + diem3) / 3
    if( dtb >= 5) and diem1 >= 3 and diem2 >= 3 and diem3 >= 3:
        return("dat")
    else:
        return("chua dat")

print(round(tinh_diem_trung_binh(diem1, diem2, diem3),2))
print(du_dieu_kien(diem1, diem2, diem3))