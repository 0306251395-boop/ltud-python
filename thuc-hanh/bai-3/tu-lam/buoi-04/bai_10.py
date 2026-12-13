try:
    tuoi = int(input("Nhap tuoi: "))
    if(tuoi >= 0):
        print("Chao ban, ban", tuoi, "tuoi!")
    else:
        print("Tuoi khong hop le")
except ValueError:
    print("Can nhap so nguyen")