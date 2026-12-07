so_vo = int(input("Nhap so quyen vo: "))
suc_chua = int(input("nhap suc chua thung: "))
so_thung_day = so_vo // suc_chua
so_vo_le = so_vo % suc_chua
can_them_thung = so_vo_le > 0
print("so thung day", so_thung_day)
print("so vo le", so_vo_le)
print("can them thung", can_them_thung)