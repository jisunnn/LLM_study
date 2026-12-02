
import pypdf

def extract_text_from_pdf(pdf_path: str) -> str:
    reader = pypdf.PdfReader(pdf_path)
    total_pages = len(reader.pages)
    print(f"📖 총 {total_pages}페이지를 로드했습니다.")

    full_text = []
    for idx, page in enumerate(reader.pages):
        text = page.extract_text()
        if text:
            full_text.append(text)

    return "\n".join(full_text)






import re

def clean_pdf_noise(text: str) -> str:
    cleaned_lines = []
    for line in text.splitlines():
        line = line.strip()

        # 1. 페이지 번호 패턴 제거 (예: "- 12 -", "Page 15 of 40", "12")
        if re.match(r"^[-–—]?\s*\d+\s*[-–—]?$", line):
            continue
        if re.match(r"^Page\s+\d+(\s+of\s+\d+)?$", line, re.IGNORECASE):
            continue

        # 2. 반복되는 저널명/학회명 및 짧은 잡음 필터링
        if len(line) <= 2:
            continue

        cleaned_lines.append(line)

    return "\n".join(cleaned_lines)