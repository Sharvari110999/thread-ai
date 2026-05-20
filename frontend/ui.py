import gradio as gr

from backend.ingestion import ingest_meeting
from backend.rag import answer_meeting_query


def ingest_transcript(transcript):

    analysis = ingest_meeting(transcript)

    return analysis.model_dump_json(indent=4)


def ask_question(question):

    response = answer_meeting_query(question)

    return response

with gr.Blocks() as app:

    gr.Markdown("# Thread AI")
    gr.Markdown("AI Organizational Memory Assistant")

    with gr.Tab("Ingest Meeting"):

        transcript_input = gr.Textbox(
            label="Meeting Transcript",
            lines=12
        )

        ingest_button = gr.Button("Ingest Meeting")

        ingestion_output = gr.Textbox(
            label="Extracted Meeting Intelligence",
            lines=15
        )

        ingest_button.click(
            fn=ingest_transcript,
            inputs=transcript_input,
            outputs=ingestion_output
        )

    with gr.Tab("Ask Questions"):

        question_input = gr.Textbox(
            label="Ask Organizational Question"
        )

        ask_button = gr.Button("Ask")

        answer_output = gr.Textbox(
            label="AI Answer",
            lines=10
        )

        ask_button.click(
            fn=ask_question,
            inputs=question_input,
            outputs=answer_output
        )
        
app.launch()