try:
    tuoi = int(input("Nhap tuoi: "))
    if(tuoi <= 0):
        print("Tuoi khong hop le")
    elif(tuoi >= 18):
        print("Truong thanh")
    else:
        print("Chua truong thanh")
except ValueError:
    print("Can nhap so nguyen")