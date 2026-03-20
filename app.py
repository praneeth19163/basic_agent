import gradio as gr
from agent import run_agent


def chat(user_message: str, history: list):
    """
    Gradio chat handler.

    Args:
        user_message: Latest message typed by the user.
        history:      List of {"role": ..., "content": ...} dicts (Gradio 6.x format).

    Returns:
        Tuple of (empty string to clear input, updated history).
    """
    # history is already in the correct format for run_agent
    response = run_agent(user_message, history)

    # Append both turns in the new messages format
    history = history + [
        {"role": "user", "content": user_message},
        {"role": "assistant", "content": response},
    ]

    return "", history


# ── Build the Gradio UI ───────────────────────────────────────
with gr.Blocks(title="AI Assistant") as demo:

    gr.Markdown("## 🤖 AI Assistant\nAsk about the **weather** in any city or request a **joke**!")

    chatbot = gr.Chatbot(height=420, label="Chat")

    with gr.Row():
        txt = gr.Textbox(
            placeholder="e.g. What's the weather in Tokyo? or Tell me a joke",
            show_label=False,
            scale=8,
        )
        btn = gr.Button("Send", scale=1, variant="primary")

    # Submit on button click or Enter key
    btn.click(chat, inputs=[txt, chatbot], outputs=[txt, chatbot])
    txt.submit(chat, inputs=[txt, chatbot], outputs=[txt, chatbot])

    gr.Examples(
        examples=["What's the weather in London?", "Tell me a joke", "Weather in Tokyo?"],
        inputs=txt,
    )


if __name__ == "__main__":
    demo.launch()
