import random
def may_chon():
    return random.choice(["keo", "bua", "bao"])

def xac_dinh_ket_qua(nguoi, may):
    if nguoi == may:
        return "Hoa"
    elif nguoi == "keo" and may == "bao":
        return "Thang"
    elif nguoi == "bua" and may == "keo":
        return "Thang"
    elif nguoi == "bao" and may == "bua":
        return "Thang"
    else:
        return "Thua"

nguoi = input("nhap lua chon cua ban: ")
if nguoi not in ["keo", "bua", "bao"]:
    print("Khong hop le")
else:
    may = may_chon()
    ket_qua = xac_dinh_ket_qua(nguoi, may)

    print("May chon:", may)
    print(ket_qua)