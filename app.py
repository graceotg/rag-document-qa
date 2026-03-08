import gradio as gr
from file_reader import read_file
from chunker import splitting_text_into_chunks
from embedder import find_relevant_chunks
from qa import ask_question


def answer_question(file, question):
    text = read_file(file.name)
    chunks = splitting_text_into_chunks(text)
    relevant = find_relevant_chunks(question, chunks)
    return ask_question(question, relevant)


demo = gr.Interface(
    fn=answer_question,
    inputs=[
        gr.File(label="Upload your document"),
        gr.Textbox(label="Ask a question")
    ],
    outputs=gr.Textbox(label="Answer")
)

demo.launch()
