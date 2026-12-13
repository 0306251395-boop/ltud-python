try:
    a = float(input("nhap do dai 1: "))
    b = float(input("nhap do dai 2: "))
    c = float(input("nhap do dai 3: "))
    if(a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a):
        print("Hop le")
    else:
        print("khong hop le")
except ValueError:
    print("Can nhap so")