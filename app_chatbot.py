# =====================================================================
# 📌 스트림릿(Streamlit) 기반 모던 웹 챗봇 풀 소스코드
# =====================================================================
import os
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

# 1. 페이지 환경 설정 (웹 브라우저 탭 타이틀 및 레이아웃)
st.set_page_config(
    page_title="DMDG AI 스마트 챗봇",
    page_icon="🤖",
    layout="centered"
)

# 2. OpenAI 클라이언트 초기화
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

st.title("🤖 DMDG 대화형 AI 챗봇")
st.caption("🚀 GPT-4o 기반 실시간 스트리밍 & 세션 메모리가 탑재된 지능형 챗봇입니다.")

# 3. 세션 메모리 초기화: 대화 이력이 없다면 기본 환영 메시지 생성
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "당신은 당목담글(DMDG) 스튜디오의 친절하고 유능한 수석 AI 컨설턴트입니다."},
        {"role": "assistant", "content": "안녕하세요! 무엇이든 물어보세요. 이전 대화 맥락을 기억하며 답변해 드립니다! 😊"}
    ]

# 4. 이전 대화 기록을 화면에 순서대로 렌더링 (system 메시지는 화면 표시 제외)
for msg in st.session_state.messages:
    if msg["role"] != "system":
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

# 5. 사용자 입력 감지
if prompt := st.chat_input("질문이나 메시지를 입력하세요..."):
    # 5-1. 사용자 질문을 화면에 렌더링하고 세션에 기록
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # 5-2. 슬라이딩 윈도우 적용: 시스템 프롬프트 + 최근 10개 메시지만 선택
    recent_context = [st.session_state.messages[0]] + st.session_state.messages[-10:]

    # 5-3. AI 응답 생성 (실시간 타자 스트리밍)
    with st.chat_message("assistant"):
        stream = client.chat.completions.create(
            model="gpt-4o",
            temperature=0.7,
            messages=recent_context,
            stream=True
        )
        # 스트림릿 내장 스트리밍 렌더러
        response_text = st.write_stream(stream)

    # 5-4. 완성된 AI 답변을 세션에 최종 저장
    st.session_state.messages.append({"role": "assistant", "content": response_text})
