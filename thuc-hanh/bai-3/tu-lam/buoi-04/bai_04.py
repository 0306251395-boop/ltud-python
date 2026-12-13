try:
    a = float(input("nhap diem: "))
    if(a < 0 or a > 100):
        print("Diem khong hop le")
    elif(a >= 90):
        print("Xuat sac")
    elif(a >= 80):
        print("Gioi")
    elif(a >= 70):
        print("Kha")
    elif(a >= 50):
        print("Trung binh")
    else:
        print("Yeu")
except ValueError:
    print("Can nhap so nguyen")
