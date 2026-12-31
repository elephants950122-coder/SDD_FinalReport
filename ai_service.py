import os
from dotenv import load_dotenv
from groq import Groq
from config import MODEL_NAME

load_dotenv()


def build_prompt(text: str, tone: str) -> str:
    return (
        f"請將以下自傳或申請動機改寫成「{tone}」的語氣，並提供 3 條修改建議。\n"
        "格式要求：\n"
        "1. 先寫「改寫：」再接改寫後的全文（可以分段）。\n"
        "2. 全文寫完後，每一行以「建議：」開頭寫一條建議。\n"
        "3. 請不要捏造原文沒有的經歷。\n\n"
        f"原文：\n{text}"
    )


def call_groq_ai(text: str, tone: str) -> str:
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("Missing GROQ_API_KEY")
    client = Groq(api_key=api_key)
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": build_prompt(text, tone)}],
    )
    return response.choices[0].message.content or ""


def fake_ai(text: str, tone: str) -> str:
    return (
        f"改寫：這是一段以「{tone}」語氣改寫後的測試內容。\n"
        "建議：可以增加具體數據。\n"
        "建議：段落結構可以更精簡。\n"
        "建議：結尾可加強申請動機。"
    )