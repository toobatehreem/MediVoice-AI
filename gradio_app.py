from brain_of_the_doctor import encode_image, analyze_image_with_query
from voice_of_the_patient import transcribe_with_groq
from voice_of_the_doctor import text_to_speech_with_gtts
import gradio as gr
from constants import GROQ_API_KEY, VISION_MODEL, STT_MODEL

system_prompt = """ You are a doctor. See the image and respond to the user.
                    Keep your answer concise (max 2 sentences).
                    No preamble, start your answer right away please."""

def process_inputs(audio_filepath, image_filepath):
    if audio_filepath:
        speech_to_text_output = transcribe_with_groq(GROQ_API_KEY=GROQ_API_KEY,
                                                     audio_filepath=audio_filepath,
                                                     stt_model=STT_MODEL)
    else:
        speech_to_text_output = ""

    if image_filepath:
        doctor_response = analyze_image_with_query(query=system_prompt + " \n " + speech_to_text_output,
                                                   encoded_image=encode_image(image_filepath),
                                                   model=VISION_MODEL)
    else:
        doctor_response = "No image provided for me to analyze"

    voice_of_the_doctor = text_to_speech_with_gtts(doctor_response, output_filepath_mp3="final.mp3", output_filepath_wav="final.wav")

    return speech_to_text_output, doctor_response, voice_of_the_doctor

iface = gr.Interface(
    fn = process_inputs,
    inputs = [
        gr.Audio(sources=["microphone"], type="filepath"),
        gr.Image(type="filepath")
    ],
    outputs = [
        gr.Textbox(label="Speech to Text"),
        gr.Textbox(label="Doctor's Response"),
        gr.Audio(label="Doctor's Voice", type="filepath", autoplay=True)
    ],
    title = "MediVoice: Multimodal Medical AI Assistant",
    description = "Speak about your symptoms and upload an image. For learning purposes only, not medical advice."
)

if __name__ == "__main__":
    iface.launch(debug=True)
