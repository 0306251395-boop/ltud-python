try:
    a = float(input("Nhap so thu nhat: "))
    b = float(input("Nhap so thu hai: "))
    c = float(input("Nhap so thu ba: "))
    trung_binh = (a + b + c) / 3
    print(trung_binh)
except ValueError:
    print("Can nhap so")