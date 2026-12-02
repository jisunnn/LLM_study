# =====================================================================
# 📌 긴 PDF 문서 및 논문 자동 분석 AI 연구원 파이프라인   rag와 연결된다.
# =====================================================================
import os
import sys
import re
import pypdf
from dotenv import load_dotenv
from openai import OpenAI

# 1. 콘솔 인코딩 보장
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

load_dotenv()
client = OpenAI()

def parse_and_clean_pdf(pdf_path: str) -> str:
    """PDF 파일을 읽어와 노이즈(머리말, 페이지 번호)를 제거하고 텍스트 반환"""
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF 파일을 찾을 수 없습니다: {pdf_path}")

    reader = pypdf.PdfReader(pdf_path)
    print(f"📄 [{os.path.basename(pdf_path)}] 로드 완료 (총 {len(reader.pages)}페이지)")

    cleaned_chunks = []
    for idx, page in enumerate(reader.pages):
        raw_text = page.extract_text() or ""

        # 라인 단위 노이즈 정제
        lines = []
        for line in raw_text.splitlines():
            line = line.strip()
            # 페이지 번호 필터링 (- 12 -, Page 3 등)
            if re.match(r"^[-–—]?\s*\d+\s*[-–—]?$", line):
                continue
            if len(line) > 2:
                lines.append(line)

        cleaned_chunks.append(f"\n[페이지 {idx+1}]\n" + "\n".join(lines))

    return "\n".join(cleaned_chunks)

def summarize_document(text_content: str, output_path: str = "summary_report.md"):
    """GPT-4o를 호출하여 전문 연구원 리포트 생성 및 파일 저장"""
    print("🧠 GPT-4o 심층 분석 엔진 가동 중... (문서 정독 및 요약문 생성)")

    system_prompt = """당신은 글로벌 톱 티어 AI 연구소의 수석 연구위원입니다.
제시된 문서를 분석하여 전문적이면서도 직관적인 마크다운 연구 보고서를 작성하세요.

반드시 아래 구조를 준수하세요:
# 📑 [문서 심층 분석 리포트]
## 1. 🎯 연구 배경 및 핵심 문제의식
## 2. 🛠️ 제안 핵심 메커니즘 및 아키텍처
## 3. 📊 정량적 성과 및 주요 검증 결과
## 4. 💡 실무 적용 시사점 및 엔지니어링 고려사항
"""

    response = client.chat.completions.create(
        model="gpt-4o",
        temperature=0.2,  # 사실에 엄격하게 입각한 요약을 위해 낮은 온도 설정
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"다음 문서 전문을 읽고 보고서를 작성하라:\n\n{text_content}"}
        ]
    )

    report = response.choices[0].message.content
    usage = response.usage

    # 결과 파일 저장
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(report)

    print("=" * 60)
    print(f"🎉 요약 리포트 저장 완료: {output_path}")
    print(f"📊 소모 토큰: 입력 {usage.prompt_tokens}개 / 생성 {usage.completion_tokens}개")
    print("=" * 60)
    return report

# ── 실행 테스트 ───────────────────────────────────────────────
if __name__ == "__main__":
    # 예시: 로컬의 PDF 파일 경로 지정
    sample_pdf = r"c:\LangGraph의 핵심 정의.pdf"

    if os.path.exists(sample_pdf):
        cleaned_text = parse_and_clean_pdf(sample_pdf)
        print(f"🧹 전처리 완료된 텍스트 길이: {len(cleaned_text):,} 자")
        # 실제 API 호출 및 리포트 저장
        # summarize_document(cleaned_text, "LangGraph_핵심요약리포트.md")
    else:
        print(f"테스트용 PDF 파일을 확인해 주세요: {sample_pdf}")
