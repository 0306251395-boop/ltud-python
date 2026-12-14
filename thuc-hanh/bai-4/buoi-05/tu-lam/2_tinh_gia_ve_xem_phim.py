try:
    tuoi = int(input("nhap tuoi: "))
    gia_goc = int(input("Nhap gia goc: "))

    def tinh_gia_ve(tuoi, gia_goc=80000):
        if(tuoi <= 0):
            print("tuoi ko hop le")
        elif(tuoi < 12):
            return gia_goc * 50 // 100
        elif(tuoi >= 60):
            return gia_goc * 70 // 100
        else:
            return gia_goc
except ValueError:
    print("can nhap so nguyen")
print(f"gia ve {tinh_gia_ve(tuoi)}")
print(f"gia ve {tinh_gia_ve(tuoi, gia_goc)}")
    