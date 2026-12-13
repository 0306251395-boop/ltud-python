diem = float(input("Nhap diem: "))
vang = int(input("Nhap so buoi vang: "))
if(diem < 0 or diem > 10):
    print("Diem ko hop le")
elif(diem >= 9 and vang == 0):
    print("Hoc bong A")
elif(diem >= 8 and vang == 1):
    print("Hoc bong B")
else:
    print("chua dat")