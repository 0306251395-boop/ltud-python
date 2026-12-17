import random
def tao_cau_hoi(can_duoi=1, can_tren=20):
    a = random.randint(can_duoi, can_tren)
    b = random.randint(can_duoi, can_tren)
    tong = a + b
    return a, b, tong

def cham_cau_tra_loi(tra_loi, dap_an, diem_dung=10):
    if tra_loi == dap_an:
        return diem_dung
    else:
        return 0

a, b, dap_an = tao_cau_hoi()
print(f"Tinh: {a} + {b} = ?")
tra_loi = int(input("Nhap cau tra loi: "))
if tra_loi == dap_an:
    print("Chinh xac")
else:
    print("Chua dung")
print("Dap an:", dap_an)
diem = cham_cau_tra_loi(tra_loi, dap_an)
print("Diem:", diem)