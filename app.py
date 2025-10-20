import gradio as gr
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, pipeline
import torch

# Model choice: a relatively small seq2seq model suitable for CPU inference in Spaces.
MODEL_NAME = "google/flan-t5-small"

device = 0 if torch.cuda.is_available() else -1

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)

pipe = pipeline("text2text-generation", model=model, tokenizer=tokenizer, device=device)

def respond(prompt):
    if not prompt or not prompt.strip():
        return "لطفاً یک پرسش وارد کنید."
    # simple generation with limits to keep it light
    out = pipe(prompt, max_length=128, do_sample=False)[0]["generated_text"]
    return out

with gr.Blocks(title="MyAI (Free, Hugging Face Space)") as demo:
    gr.Markdown("<h2>MyAI — سازنده: امیر علی قجر</h2>")
    txt = gr.Textbox(lines=4, placeholder="سوالت رو اینجا بنویس...")
    btn = gr.Button("ارسال")
    out = gr.Textbox(label="پاسخ", interactive=False)
    btn.click(respond, inputs=txt, outputs=out)

if __name__ == '__main__':
    demo.launch()
