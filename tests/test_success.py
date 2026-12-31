import sys
from logic import process_autobiography
from ai_service import fake_ai

def test_success_with_fake_ai():
    msg, rewrite, suggestions = process_autobiography("我" * 60, "正式", ai_func=fake_ai)
    assert "改寫完成" in msg
    assert "送出前請再自己讀一遍。" in msg
    assert rewrite != ""
    assert len(suggestions.splitlines()) == 3