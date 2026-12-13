try:
    a = float(input("Nhap do dai 1: "))
    b = float(input("Nhap do dai 2: "))
    c = float(input("Nhap do dai 3: "))

    if(a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a):
        if(a == b and b == c):
            print("deu")
        elif(abs(a*a + b*b - c*c) < 0.000001 or abs(a*a + c*c - b*b) < 0.000001 or abs(b*b + c*c - a*a) < 0.000001):
            if(a == b or a == c or b == c):
                print("vuong can")
            else:
                print("vuong")
        elif(a == b or a == c or b == c):
            print("can")
        else:
            print("thuong")
    else:
        print("khong hop le")
except ValueError:
    print("Can nhap so")