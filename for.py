datas = [11,22,33,44,55]

print(datas[0])

for db in datas:
    print(db)

'''
for s in datas:
    if s.c('반복'):
        count = count + 1
'''

# 일반 for문
numbers1 = []
for i in range(10): # range : 정수 생성 함수
    numbers1.append(i)

print(numbers1)

# 내포리스트(리스트 컴프리헨션) (실무에서 더 많이 쓰임, 실행 코드라인이 더 많고 apand 굳이 필요없어서)
numbers2 = [i for i in range(10)] #range부터 실행
squares = [i * i for i in range(1,6)]
pairs = [(x, y) for x in ['A','B'] for y in [1,2]] #이중for문

print(numbers2)
print(squares)
print(pairs)

#삼항 연산자 구조의 내포리스트
results = ["짝" if i % 2 == 0 else "홀" for i in range(1,6)]

print(results)

#슬라이싱 중요 리스트를 값으로 가진 리스트가 중요

db_list = [[1,2],[3,6],[7,4]]
print(db_list[1][1])
print(db_list[2][0])

del_list = db_list.pop(0)
print(del_list)

#딕셔너리 : 데이터분석 때 자주 사용됨
user =  {"name":"kaly", "age":20, "subject":"과학"}

print(user.keys()) #키 전체를 반환
print(user.values())
print(user.items())

for key, value in user.items():
    print(f"{key}는 {value}입니다.") # f사용해야 {}부분을 변수로 인식


#튜플 주의점: 튜블의 내부의 값이 하나일땐 ,를 마지막에 붙여야 함.


