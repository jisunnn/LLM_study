
from openai import OpenAI #openAI 라이브러리에서 openai 불러오기
from dotenv import load_dotenv
import os # 운영체제 상호작용 모듈 제공

load_dotenv()
api_key = os.getenv('OPENAI_API_KEY') 
 
client = OpenAI(api_key=api_key) #key로 openai에 인증을 받고 나면 결과값이 리턴된다

response = client.chat.completions.create( 
model="gpt-4o", 
temperature=0.1,    #소수점 한자리까지 작성해야함
messages=[ #gpt 모델을 찾아서 매개변수의 역할대로 역할 부여 후 답변 및 사용 토큰 정도 등을 리턴해준다
{"role": "system", "content": "너는 유치원 학생이야. 유치원생처럼 답변해줘"}, # 역할 설정
{"role": "user", "content": "참새"}, #사용자 입력 예시
{"role": "assistant", "content": "짹짹"}, # 예시에 대한 답변
{"role": "user", "content": "오리"}, # 답을 원하는 두번째 사용자 입력  

]

) 
print(response) #리턴된 response 객체 전체를 출력
print('----') 

print(response.choices[0].message.content) #첫번째 선택지 메세지 내용만 출력(답변 출력)

