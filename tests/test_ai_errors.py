import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from logic import process_autobiography


def test_ai_exception():
    def broken_ai(text, tone):
        raise RuntimeError("API error")

    msg, _, _ = process_autobiography("我" * 60, "正式", ai_func=broken_ai)
    assert msg == "AI 暫時無法回應，請稍後再試。"


def test_ai_bad_format():
    def bad_format_ai(text, tone):
        return "沒有指定開頭的回覆"

    msg, _, _ = process_autobiography("我" * 60, "正式", ai_func=bad_format_ai)
    assert msg == "AI 回覆格式不正確，請再試一次。"
