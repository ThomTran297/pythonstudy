#BIẾN SỐ VÀ CÁC KIỂU DỮ LIỆU
#khai báo a, dán a bằng 12, đổi a bằng 9, tăng a thêm 1 đơn vị
#để xóa biến số khỏi bộ nhớ, dùng lệnh del
# a = 12
# print (a)
# a=9
# print(a)
# a=a+1
# print(a)
# del(a)
# print(a)
#các kiểu dữ liệu 
#kiểu số nguyên number integer số nguyên, boolean true false, float point number kiểu số có dấu phẩy, complex number kiểu số phức

import random
limit = 18

age1 = 17

age2 = 18

age3 = 19

def checkAge(age) :
    if age > 18 :
        print('yes you can buy')
    else:
        print('no you are underage')

checkAge(age1)
checkAge(age2)
checkAge(age3)

for i in range(1000000000):
    age = random.randint(1,100)
    checkAge(age)