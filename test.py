print('hello python')

#print('파이썬' + 3) #typeError
#print('파이썬' - 3) #typeError
#print('파이썬' / 3) #typeError
print('파이썬' * 3) #파이썬파이썬파이썬

print('a','b') #a b

b = True
#print(m1 + m2) #30
#print(m1 + m2, b) #30 True

ipt = input('입력') #input으로 들어온 값은 문자 타입으로 저장됨
print(ipt)
#print(ipt + 3)

m1 = input('첫번째 수')
m2 = input('두번째 수')


#int타입으로 형변환 : int()
#float타입으로 형변환 : float()
#특정 변수의 type을 리턴 : type() 리턴 결과 int, float, str

def chg(a):
    if type(a) == int :
        return int(a)
    elif type(a) == float:
        return float(a)
    else : return str(a)

chg(m1)
chg(m2)   




snk = input('과자를 몇 개 구매하나요?')
lam = input('라면을 몇 개 구매하나요?')
ham = input('햄을 몇 개 구매하나요?')

sum = (int(snk) * 1300) + (int(lam) * 1200) + (int(ham) * 2400)
print('할인전 금액 : ' + str(sum) + '원')

dis_sum = sum * 0.8
print('할인 후 금액 : ' + str(dis_sum) + '원')







#조건문 if 조건 : 

price = input('구매금액')

if int(price) < 50000 :
    print('배송비 2500원이 추가됩니다.')


