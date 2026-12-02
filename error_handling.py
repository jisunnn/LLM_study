import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai.errors import APIError

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def safe_generate(prompt: str, retries: int = 3) -> str:
    for attempt in range(1, retries + 1):
        try:
            res = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )
            return res.text
        except APIError as e:
            print(f"⚠️ API 호출 오류 발생 (시도 {attempt}/{retries}): {e.message}")
            if attempt == retries:
                raise e
            time.sleep(2 ** attempt)  # 지수 백오프(Exponential Backoff) 대기

if __name__ == "__main__":
    result = safe_generate("API 안정성 테스트 완료.")
    print("결과:", result)
