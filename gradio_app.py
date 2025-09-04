import os
import gradio as gr

from brain import encode_image, analyze_image_with_query
from voice_pat import transcribe_with_groq
from voice_doc import text_to_speech_with_gtts, text_to_speech_with_elevenlabs

system_prompt = """You are a smart and friendly study assistant for college students (1st & 2nd year).
You help students understand concepts, summarize notes, explain programming code, debug errors, and analyze diagrams and solve integration problems step by step.
If a math expression is given in the image, solve it clearly and show the working if possible. 
If an image is provided, describe it concisely and answer the student's question about it.
Your answers should be clear and to the point, avoiding unnecessary complexity. 
Do not use phrases like 'According to the image' or 'As an AI assistant'. Start your answer directly with helpful information."""

def process_inputs(audio_filepath, image_filepath):
    speech_to_text_output = transcribe_with_groq(
        GROQ_API_KEY=os.environ.get("GROQ_API_KEY"),
        audio_filepath=audio_filepath,
        stt_model="whisper-large-v3"
    )

    if image_filepath:
        study_response = analyze_image_with_query(
            query=system_prompt + " " + speech_to_text_output,
            encoded_image=encode_image(image_filepath),
            model="llama-3.2-11b-vision-preview"
        )
    else:
        study_response = "No image provided. Please ask your question."
    study_voice_response = text_to_speech_with_gtts(
        input_text=study_response, output_filepath="final.mp3"
    )

    return speech_to_text_output, study_response, study_voice_response

iface = gr.Interface(
    fn=process_inputs,
    inputs=[
        gr.Audio(sources=["microphone"], type="filepath"),
        gr.Image(type="filepath")
    ],
    outputs=[
        gr.Textbox(label="Converted Text (Your Question)"),
        gr.Textbox(label="Study Buddy's Answer"),
        gr.Audio("final.mp3")
    ],
    title="📚 Study Buddy - AI Tutor for College Students"
)

iface.launch(debug=True)
