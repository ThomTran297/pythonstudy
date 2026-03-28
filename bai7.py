x = 4
#a. x=x+9
'''x += 9
print(x)'''
#b. x=x/2
'''x /= 2
print(x)'''
# c. x = x-1
'''x-=1
print(x)'''
#d. y = 2, rut gon bieu thuc x=x-(y+7)
'''y = 2
x-=y+7
print(x)'''
#e. x=3*x
'''x*=3
print(x)'''
#nhap vao ngay, thang, nam sinh, in ra ket qua la so tuoi chinh xac den ngay
import datetime
ngay_sinh = int(input('moi ban nhap vao ngay sinh: '))
thang_sinh = int(input('moi ban nhap vao thang sinh: '))
nam_sinh = int(input('moi ban nhap vao nam sinh: '))
today = datetime.today
day=today.day
month=today.month
year=today.year
age_year= year - nam_sinh
age_month=abs(month - thang_sinh)
age_day=abs(day-ngay_sinh)
print('so tuoi hien taij cua ban la: ',age_year,'tuoi',age_month,'thang va' ,age_day,'ngay.')