import gradio as gr
from config import TONES
from logic import process_autobiography

with gr.Blocks() as demo:
    gr.Markdown("請貼上 50–800 字的自傳或申請動機，選擇語氣後點擊開始改寫。")
    text_input = gr.Textbox(label="原文輸入", lines=8)
    tone_dropdown = gr.Dropdown(choices=TONES, value=TONES[0], label="語氣")
    submit_btn = gr.Button("開始改寫")
    status_output = gr.Textbox(label="狀態訊息")
    rewrite_output = gr.Textbox(label="改寫結果", lines=8)
    suggestions_output = gr.Textbox(label="修改建議", lines=4)

    submit_btn.click(
        fn=process_autobiography,
        inputs=[text_input, tone_dropdown],
        outputs=[status_output, rewrite_output, suggestions_output],
    )

if __name__ == "__main__":
    demo.launch()