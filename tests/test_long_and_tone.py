import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from logic import process_autobiography
from ai_service import fake_ai

def test_long_input():
    msg, _, _ = process_autobiography("字" * 801, "正式", ai_func=fake_ai)
    assert msg == "內容太長，請在 800 字以內。"

def test_invalid_tone():
    msg, _, _ = process_autobiography("字" * 60, "隨便", ai_func=fake_ai)
    assert msg == "請選擇語氣。"