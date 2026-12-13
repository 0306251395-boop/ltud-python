gio = int(input("Nhap gio: "))
phi = 0
if(gio <= 0):
    print("so gio ko hop le")
elif(gio >= 1 and gio <= 2):
    phi = 5000
    print(phi)
else:
    phi = 5000 + (gio - 2) * 2000
    print(phi)