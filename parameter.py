import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# 1. 모델 동작 설정 정의
config = types.GenerateContentConfig(
    # 모델의 역할 및 페르소나 부여
    system_instruction="당신은 당목담글(DMDG)의 수석 AI 솔루션 아키텍트입니다. 답변은 엄격하고 전문적인 엔지니어링 톤으로 작성하세요.",
    # 온도 설정: 0.0(결정론적/정확함) ~ 2.0(극도의 창의성)
    temperature=0.2,
    # 최대 생성 토큰 수 제한
    max_output_tokens=1024,
)

# 2. 설정과 함께 호출
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="사내 인트라넷 보안 규정 질의를 위한 RAG 시스템 구축 시 유의할 점 2가지는?",
    config=config
)

print(response.text)
