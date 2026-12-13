try:
    nam = int(input("Nhap nam: "))
    if(nam <= 0):
        print("nam khong hop le")
    if nam % 400 == 0 or(nam % 4 == 0 and nam % 100 != 0):
        print("Nam nhuan")
    else:
        print("Khong phai nam nhuan")
except ValueError:
    print("Can nhap so nguyen")