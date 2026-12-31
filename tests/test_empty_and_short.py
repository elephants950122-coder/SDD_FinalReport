import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from logic import process_autobiography
from ai_service import fake_ai

def test_empty_input():
    msg, _, _ = process_autobiography("   ", "正式", ai_func=fake_ai)
    assert msg == "請先貼上自傳內容。"

def test_short_input():
    msg, _, _ = process_autobiography("太短了", "正式", ai_func=fake_ai)
    assert msg == "內容太短，請至少寫 50 字。"