try:
    n = int(input("Nhap so nguyen: "))

    if(n % 2 == 0):
        print("chan")
    else:
        print("le")
except ValueError:
    print("Can nhap so nguyen")