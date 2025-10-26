"""
Gradio Web Interface for Job Interview Chatbot

This script creates a user-friendly web interface for the interview chatbot using Gradio.
Users can interact with the chatbot to learn about Mostafa Abla and get answers to typical
interview questions.

"""

import os
import gradio as gr
import chatbot
import base64
import mimetypes

# ---------- Paths & Assets ----------
project_root = os.path.dirname(os.path.abspath(__file__))
logo_path = os.path.join(project_root, "logo.png")


def _data_uri(path: str) -> str:
    """Convert image file to base64 data URI for embedding in HTML"""
    mime, _ = mimetypes.guess_type(path)
    if mime is None:
        mime = "image/png"
    with open(path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    return f"data:{mime};base64,{b64}"


# ---------- Greeting message ----------
greeting = """
Hi! I'm a chatbot that knows a lot about **Mostafa Abla** and can answer typical interview questions about him.

Ask me about his work experience, technical skills, education, or personal strengths!

You can view the source code [here](https://github.com/Mostafa-M-Abla/job-interview-chatbot).

"""


def build_interview_section(visible: bool = False):
    """
    Build the Interview Chatbot UI into the CURRENT gr.Blocks context.
    Returns (container_column, back_button).
    """
    # --- CSS Styling (matching CarAdvisor app style) ---
    gr.HTML("""
    <style>
      /* Shared width so header, logo and chat line up */
      #interview-app-container { max-width: 1200px; margin: 0 auto; }

      /* 20% larger logo */
      :root { --logo-size:140px; }

      /* Header: [spacer] [centered title] [logo] */
      #interview-app-header {
          display: flex;
          align-items: flex-start;
          gap: 16px;
          padding: 0 12px;
          margin-top: -13px;
          margin-bottom: 0;       /* remove bottom gap below title */
      }
      #interview-app-header .spacer { width: var(--logo-size); }

      #interview-app-title { flex: 1; text-align: center; }
      #interview-app-title h1 { margin: 0; font-weight: 800; }

      #interview-app-logo img {
          height: var(--logo-size);
          width: var(--logo-size);
          object-fit: contain;
          display: block;
          border-radius: 16px;
      }

      /* Description: left-aligned and moved up */
      #interview-app-desc-md {
          text-align: left;
          padding: 0 0 0 12px;
          max-width: 1100px;
          margin-left: 0;
          margin-top: -90px;       /* pull description closer to title */
      }

      #interview-app-desc-md .prose,
      #interview-app-desc-md.prose,
      #interview-app-desc-md > *:first-child,
      #interview-app-desc-md p:first-child {
          margin-top: 0 !important;
      }

      @media (max-width: 640px) {
          :root { --logo-size: 70px; }
          #interview-app-desc-md { padding-left: 8px; margin-top: -10px; }
      }

      /* Hide Gradio footer buttons */
      footer, .footer, [class*="footer"] { display: none !important; }

      /* Examples grid */
      #interview-app-container [class*="examples"] {
          display: grid !important;
          grid-template-columns: repeat(2, 1fr) !important;
          gap: 10px !important;
      }
      #interview-app-container [class*="examples"] button {
          background: #f0f4f8 !important;
          border: 2px solid #d1dbe6 !important;
          border-radius: 8px !important;
          padding: 12px 16px !important;
          cursor: pointer !important;
          transition: all 0.2s ease !important;
          box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05) !important;
          font-size: 14px !important;
          text-align: left !important;
      }
      #interview-app-container [class*="examples"] button:hover {
          background: #e3edf7 !important;
          border-color: #6b9bd1 !important;
          box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1) !important;
          transform: translateY(-2px) !important;
      }
      #interview-app-container [class*="examples"] button:active {
          transform: translateY(0) !important;
          box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05) !important;
      }

      /* Tablet: 2 columns */
      @media (max-width: 1024px) {
          #interview-app-container [class*="examples"] {
              grid-template-columns: repeat(2, 1fr) !important;
          }
      }
      /* Mobile: 1 column */
      @media (max-width: 768px) {
          #interview-app-container [class*="examples"] {
              grid-template-columns: 1fr !important;
          }
      }

      /* Back button sized like chat */
      #interview-back-btn {
          max-width: 700px !important;
          width: 100% !important;
          display: block !important;
          margin: 0 auto !important;
      }
    </style>
    """)

    with gr.Column(visible=visible, elem_id="interview-root") as container:
        with gr.Column(elem_id="interview-app-container"):
            # Header with logo
            gr.HTML(
                f"""
                <div id="interview-app-header">
                  <div class="spacer" aria-hidden="true"></div>
                  <div id="interview-app-title">
                    <h1>💼 Job Interview Chatbot</h1>
                  </div>
                  <div id="interview-app-logo">
                    <img src="{_data_uri(logo_path)}" alt="Logo" />
                  </div>
                </div>
                """,
                container=False,
            )

            # Description rendered as Markdown, anchored left
            gr.Markdown(greeting, elem_id="interview-app-desc-md", container=False)

            # Chat area - matching configuration
            gr.ChatInterface(
                fn=chatbot.chat,
                title=None,
                description=None,
                cache_examples=False,
                chatbot=gr.Chatbot(height="57vh", show_copy_button=True, type="messages"),
                examples=[
                    "Where did Mostafa work most recently?",
                    "Which Languages does Mostafa speak?",
                    "Tell me 3 points of strength about Mostafa",
                    "Does Mostafa has Leadership experience?",
                ],
            )

        back_btn = gr.Button("⬅️ Back", elem_id="interview-back-btn")

    return container, back_btn


# ---------- Standalone mode ----------
if __name__ == "__main__":
    with gr.Blocks(theme=gr.themes.Soft(primary_hue="blue", secondary_hue="slate")) as demo:
        section, _ = build_interview_section(visible=True)

    demo.launch(
        share=False,
        server_name="0.0.0.0",
        server_port=7860,
        show_error=True,
        inbrowser=True,
    )
