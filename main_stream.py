import os
import sys
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

prompt = "트랜스포머의 Self-Attention 메커니즘을 초보자도 이해하기 쉽게 비유를 들어 설명해줘."

print("🌊 [실시간 스트리밍 수신 중...]:\n")

# generate_content_stream 메서드로 청크 단위 수신
response_stream = client.models.generate_content_stream(
    model="gemini-3.5-flash-lite",
    contents=prompt
)

for chunk in response_stream:
    # 각 청크의 텍스트를 줄바꿈 없이 즉시 터미널에 플러시(flush) 출력
    if chunk.text:
        print(chunk.text, end="", flush=True)

print("\n\n🏁 [스트리밍 완료]")
