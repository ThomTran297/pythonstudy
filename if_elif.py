#elif
#nhap vao man hinh so a va b, so sanh a va b
'''a = int(input('nhap vao so a: '))
b = int(input('nhap vao so b: '))
if a > b :
    print ('a lon hon b')
elif a == b:
    print('a bang b')
else:
    print ('a nho hon b')'''
# viet chuong trinh nhap vao so nguyen tu ban phim, cho biet so do chan hay le
'''a = int(input('nhap vao mot so: '))
if a % 2 == 0:
    print('so',a,' la so chan')
else:
    print('so',a,' la so le')'''
# viet code nhap vao diem trung binh mon, cho biet diem do thuoc loai kha, gioi, trung binh, yeu
# >= 9 gioi, tu 7 den 9 kha, tu 5 den <7 trung binh, <5 yeu
'''a = float(input('nhap vao diem trung binh mon: '))
if a >= 9:
    print('xep loai gioi')
elif 7<=a<9:
    print('xep loai kha')
elif 5<=a<7:
    print('xep loai kha trung binh')
else:
    print('xep loai yeu')'''
# viet code nhap vao 1 nam duong lich, ktra xem nam do coa phai nam nhuan hay khong
# nam nhuan la nam chia het cho 4 va khong chia het cho 100 hoac la nam chia het cho 400
'''nam = int(input('nhap vao mot nam bat ki: '))
if nam%4==0 and nam%100!=0 or nam%400==0:
    print('nam',nam,'la nam nhuan')
else:
    print('nam',nam,'khong phai la nam nhuan')'''
#viet code dem so ngay trong thang: 
# 1,3,5,7,8,10,12 thi co 31 ngay
# 4,6,9,11 thi co 30 ngay
# neu thang 2 thi yeu cau nhap them nam, nam nhuan thi 29 ngay, nam khong nhuan thi 28 ngay
'''thang = int(input('nhap vao thang: '))
if thang == 1 or thang == 3 or thang == 5 or thang == 7 or thang == 8 or thang == 10 or thang == 12:
    print('thang co 31 ngay')
elif thang in (4,6,9,11):
    print('thang co 30 ngay')
elif thang ==2:
    nam= int(input('nhap nam: '))
    if nam %400==0 or nam%4==0 and nam%100!=0:
        print('thang co 29 ngay')
    else:
        print('thang co 28 ngay')'''


# viet code giai he phuong trinh bac 2: ax" + bx + c
'''a = float(input('nhap vao he so a: '))
b = float(input('nhap vao he so b: '))
c = float(input('nhap vao he so c: '))
delta = b*b -4*a*c
if delta < 0:
    print('phuong trinh vo nghiem')
elif delta == 0:
    print('phuong trinh co nghiem kep: ',-b/(2*a))
elif delta > 0:
    print('phuong trinh co hai nghiem: nghiem 1 la: ',(-b+delta**0.5)/a*2,('nghiem 2 la: ',(-b-delta**0.5)/a*2))'''


#viet chuong trinh kiem tra thang trong nam thuoc quy may
# thang 1,2,3 quy 1 / 4,5,6 quy 2/ 7,8,9 quy 3/ 10 11 12 quy 4
'''thang = int(input('nhap vao thang bat ki: '))
if thang in(1,2,3):
    print('thang',thang,'thuoc quy 1')
elif thang in(4,5,6):
    print('thang',thang,'thuoc quy 2')
elif thang in(7,8,9):
    print('thang',thang,'thuoc quy 3')
elif thang in(10,11,12):
    print('thang',thang,'thuoc quy 4')
else:
    print('khong dung, xin vui long nhap lai')'''

