# Setup GROQ API Key
from constants import GROQ_API_KEY, VISION_MODEL

# Convert image to the required format

import base64 #converts bits to string

def encode_image(image_path):
    with open(image_path, "rb") as image_file:
        encoded_image = base64.b64encode(image_file.read()).decode('utf-8')
    return encoded_image

# Setup Multimodal LLM
from groq import Groq

def analyze_image_with_query(query, model, encoded_image):

    client = Groq(api_key=GROQ_API_KEY)

    messages = [
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": query
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{encoded_image}",
                    },
                },
            ],
        }
    ]

    chat_completion = client.chat.completions.create(messages=messages, model=model)

    return chat_completion.choices[0].message.content


if __name__ == "__main__":
    # Quick test: python brain_of_the_doctor.py
    system_prompt = """You are a doctor. See the image and respond to the user. Keep your answer concise (max 2 sentences).
                    No preamble, start your answer right away please."""
    speech_to_text_output = "There is something wrong with my face. Can you identify the problem"

    doctor_response = analyze_image_with_query(query=system_prompt + " \n " + speech_to_text_output,
                                               encoded_image=encode_image("acne.jpg"),
                                               model=VISION_MODEL)
    print(doctor_response)
