from transformers import AutoModelForSpeechSeq2Seq, AutoProcessor, pipeline
import torch

device = "cuda:0" if torch.cuda.is_available() else "cpu" #gpu 설정
model_id = "openai/whisper-large-v3-turbo"

# 로컬 최고 속도/고정밀 모델 로드
pipe = pipeline(
    "automatic-speech-recognition",
    model=model_id,
    torch_dtype=torch.float16 if device != "cpu" else torch.float32,
    device=device
)

result = pipe("confidential_meeting.mp3", generate_kwargs={"language": "korean"})
print("로컬 보안 전사 완료:", result["text"])