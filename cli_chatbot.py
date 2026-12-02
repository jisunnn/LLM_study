import os
import sys
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
#client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# 시스템 지침 설정
SYSTEM_PROMPT = {"role": "system", "content": "당신은 간결하고 재치 있는 AI 친구입니다."}

# 최근 유지할 대화 턴 수 (1턴 = 사용자 질문 1개 + AI 답변 1개 = 2개 메시지)
MAX_TURNS = 3
history = [] # 대화내용 append용 list

print("=" * 60)
print("🤖 당목담글 스마트 콘솔 챗봇 가동 (종료하려면 'exit' 입력)")
print("=" * 60)

while True:
    try:
        user_input = input("\n나: ").strip()
    except (KeyboardInterrupt, EOFError):
        print("\n대화를 종료합니다.")
        break

    if not user_input:
        continue
    if user_input.lower() in ["exit", "quit", "종료"]:
        print("🤖 AI: 대화를 종료합니다. 좋은 하루 보내세요!")
        break

    # 1. 사용자 질문을 이력에 추가
    history.append({"role": "user", "content": user_input})

    # 2. 슬라이딩 윈도우 적용: 최근 (MAX_TURNS * 2)개 메시지만 추출
    windowed_messages = [SYSTEM_PROMPT] + history[-(MAX_TURNS * 2):]

    # 3. API 호출
    response = client.chat.completions.create(
        model="gpt-4o",
        temperature=0.7,
        messages=windowed_messages
    )

    ai_reply = response.choices[0].message.content
    print(f"🤖 AI: {ai_reply}")

    # 4. AI 답변을 이력에 추가
    history.append({"role": "assistant", "content": ai_reply})
