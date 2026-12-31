from config import TONES, MIN_LENGTH, MAX_LENGTH, MAX_SUGGESTIONS
from ai_service import call_groq_ai


def count_chars(text: str) -> int:
    return len("".join(text.split()))


def parse_ai_response(raw_text: str):
    if "改寫：" not in raw_text:
        return None, []
    after_prefix = raw_text.split("改寫：", 1)[1]
    lines = after_prefix.splitlines()
    rewrite_lines = []
    suggestions = []
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("建議："):
            suggestions.append(stripped)
        else:
            rewrite_lines.append(line)
    rewrite_text = "\n".join(rewrite_lines).strip()
    return rewrite_text, suggestions[:MAX_SUGGESTIONS]


def process_autobiography(text: str, tone: str, ai_func=call_groq_ai):
    if not text or not text.strip():
        return "請先貼上自傳內容。", "", ""

    orig_len = count_chars(text)
    if orig_len < MIN_LENGTH:
        return f"內容太短，請至少寫 {MIN_LENGTH} 字。", "", ""
    if orig_len > MAX_LENGTH:
        return f"內容太長，請在 {MAX_LENGTH} 字以內。", "", ""

    if tone not in TONES:
        return "請選擇語氣。", "", ""

    try:
        raw_reply = ai_func(text, tone)
    except Exception:
        return "AI 暫時無法回應，請稍後再試。", "", ""

    rewrite_text, suggestions = parse_ai_response(raw_reply)
    if rewrite_text is None:
        return "AI 回覆格式不正確，請再試一次。", "", ""

    new_len = count_chars(rewrite_text)
    msg = f"改寫完成，共 {new_len} 字。"
    if new_len > orig_len * 1.5:
        msg += "改寫後比原文長很多，請確認內容。"
    msg += "送出前請再自己讀一遍。"

    suggestions_text = "\n".join(suggestions)
    return msg, rewrite_text, suggestions_text