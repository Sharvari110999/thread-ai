import gradio as gr

from backend.ingestion import ingest_meeting
from backend.rag import answer_meeting_query

# Store chat history during the session
chat_history = []


def ingest_handler(transcript):

    if not transcript.strip():
        return "⚠️ Please paste a meeting transcript."

    try:

        analysis = ingest_meeting(transcript)

        output = f"""
# ✅ Meeting Successfully Ingested

## Decisions
{chr(10).join(f"- {d}" for d in analysis.decisions)}

## Blockers
{chr(10).join(f"- {b}" for b in analysis.blockers)}

## Unresolved Questions
{chr(10).join(f"- {q}" for q in analysis.unresolved_questions)}

## People
{", ".join(analysis.people)}

## Dependencies
{chr(10).join(f"- {d}" for d in analysis.dependencies)}
"""

        return output

    except Exception as e:
        return f"❌ Error during ingestion:\n\n{str(e)}"


def ask_handler(question):

    global chat_history

    if not question.strip():
        return "⚠️ Please enter a question."

    try:

        answer = answer_meeting_query(
            question,
            chat_history
        )

        chat_history.append((question, answer))

        return answer

    except Exception as e:
        return f"❌ Error:\n\n{str(e)}"


with gr.Blocks(title="Thread AI") as demo:

    gr.Markdown("# 🧠 Thread AI")
    gr.Markdown(
        "### Organizational Memory Assistant"
    )

    with gr.Tab("📥 Ingest Meeting"):

        transcript = gr.Textbox(
            label="Meeting Transcript",
            lines=20,
            placeholder="Paste your meeting transcript here..."
        )

        ingest_btn = gr.Button(
            "📥 Ingest Meeting",
            variant="primary"
        )

        analysis_output = gr.Markdown()

    with gr.Tab("🧠 Ask Memory"):

        question = gr.Textbox(
            label="Question",
            placeholder="Example: What did we decide about authentication?"
        )

        ask_btn = gr.Button(
            "🔍 Ask Memory",
            variant="primary"
        )

        answer_output = gr.Markdown()

    ingest_btn.click(
        fn=ingest_handler,
        inputs=transcript,
        outputs=analysis_output
    )

    ask_btn.click(
        fn=ask_handler,
        inputs=question,
        outputs=answer_output
    )

demo.launch()