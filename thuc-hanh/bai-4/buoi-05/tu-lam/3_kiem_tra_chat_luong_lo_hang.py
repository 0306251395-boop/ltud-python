try:
    tong_so = int(input("Nhap tong so san pham: "))
    so_loi = int(input("Nhap so san pham loi: "))
    def phan_tich_lo_hang(tong_so,so_loi):
        sodat = tong_so - so_loi
        ti_le_loi = so_loi / tong_so * 100
        dat = ti_le_loi<=5
        return sodat, ti_le_loi, dat
    sodat, ti_le_loi, dat = phan_tich_lo_hang(tong_so, so_loi)
    print(sodat)
    print(ti_le_loi,"%")
    if(dat):
        print("Dat yeu cau")
    else:
        print("Khong dat yeu cau")
except ValueError:
    print("Can nhap so nguyen")