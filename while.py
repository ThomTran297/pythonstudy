#viet chuong trinh nhap vao n so tu ban phim, n nam trong khoang tu 1 den 99
#note: dung vong lap while khi ta khong biet so lan lap la bai nhieu
n = int(input('nhap vao 1 so tu 1 den 99: '))
while n<1 or n>99 :
    print('nhap lai n, n chi dc tu 1 den 99')
else:
    print('so ban vua nhap la:',n)