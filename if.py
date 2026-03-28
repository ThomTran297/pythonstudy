#cau lenh If
#nhap vao tuoi cua ban, thong bao ban la thanh nien hay chua la thanh nien
#<16 chua la thnah nien, >=16 la thanh nirn
'''tuoi = int(input('nhap vao so tuoi cua ban: '))
if tuoi < 16:
    print('ban chua phai la thanh nien.')
else:
    print('chuc mung, ban la thanh nien')'''
#bai 2:
#nhap vao so diem cac mon thi dai hoc, diem trung binh >= 7.5 pass, nguoc lai thi truot
'''toan = float(input('nhap vao diem thi mon toan: '))
van = float(input('nhap vao diem thi mon ngu van: '))
anh =  float(input('nhap vao diem thi mon tieng anh: '))
diem_trung_binh = (toan + van + anh)/3
print('diem trung ninh cua ban la: ',diem_trung_binh)
if diem_trung_binh < 7.5:
    print('sorry, you failed')
else:
    print('congratulation, you passed')'''
#nhap vao mot nam, kiem tra nam do co phai nam nhuan hay khong?
#nam nhuan la nam chia het cho 400 hoac chia het cho 4 va khong chia het cho 100
'''nam = int(input('nhap vao mot nam bat ky: '))
if nam % 400 == 0:
    print('nam',nam,'la nam nhuan')
else:
    print('nam',nam,'khong phai nam nhuan')'''
#cach 2
'''nam = int(input('nhap vao mot nam bat ky: '))
if nam%4==0 and nam%100!=0:
    print('nam',nam,'la nam nhuan')
else:
    print('nam',nam,'khong phai nam nhuan')'''
# viet code nhap vao ho ten hoc sinh, diem trung binh hoc ki, va xep loai hoc luc
#nho hon 5 yeu, 5.1 den 6.9 trung binh, 7 den 8.9 kha, 9 tro len la gioi
'''ho_ten = input('nhap ho va ten: ')
dtb = float(input('nhao vao diem trung binh: '))
if dtb <5:
    print('hoc sinh',ho_ten,'xep loai hoc luc kem')
else:
    if dtb >= 5.1 and dtb <= 6.9:
        print('hoc sinh',ho_ten,'xep loai hoc luc trung binh')
    else:
        if dtb >=7 and dtb <9:
            print('hoc sinh',ho_ten,'xep loai hoc luc kha')
        else:
            print('hoc sinh',ho_ten,'xep loai hoc luc gioi')'''

#viet code giai he phuong trinh bac nhat 2 an, cac he so nhap tu ban phim vao
