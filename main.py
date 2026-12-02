import os
from dotenv import load_dotenv
from google import genai

# 1. .env 파일의 환경 변수를 운영체제 환경으로 로드
load_dotenv()

# 2. 최신 공식 클라이언트 인스턴스 생성
# (GEMINI_API_KEY 환경변수가 설정되어 있으면 자동으로 감지합니다)
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

print("✅ Google GenAI Client 초기화 성공!")


# Gemini 2.5 Flash 호출
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="스마트 팩토리 공정에서 자율 AI 에이전트가 필요한 이유를 핵심 3가지로 설명해줘."
)

# 1. 생성된 답변 텍스트 출력
print("🤖 [Gemini 3.8 답변]:\n")
print(response.text)

# 2. 토큰 사용량 메타데이터 확인
print("\n" + "=" * 50)
if response.usage_metadata:
    print(f"📊 입력(Prompt) 토큰 수: {response.usage_metadata.prompt_token_count}")
    print(f"📊 생성(Candidates) 토큰 수: {response.usage_metadata.candidates_token_count}")
    print(f"📊 총 사용 토큰 수: {response.usage_metadata.total_token_count}")
