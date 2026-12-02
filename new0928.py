#조건문 if 조건 : 

price = input('구매금액')

if int(price) < 50000 :
    print('배송비 2500원이 추가됩니다.')




daytype = input('주중인지 주말인지 입력')

if daytype == '주중':
    print('아침 7시입니다! 주인님 일어나세요!')
else :
    print('아침 10시입니다! 주인님 일어나세요!')







date = input('날짜를 입력하세요 : ')

if int(date) % 2 == 0 :
    print('짝수번호 차량만 통행 가능합니다. 홀수번호 차주는 오늘 대중교통을 이용하세요.')
else : 
    print('홀수번호 차량만 통행 가능합니다. 짝수번호 차주는 오늘 대중교통을 이용하세요.')





