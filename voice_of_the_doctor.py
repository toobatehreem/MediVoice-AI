# Setup Text to Speech - TTS-models gTTS & ElevenLabs
import subprocess
import platform
from gtts import gTTS
from pydub import AudioSegment
from elevenlabs import save
from elevenlabs.client import ElevenLabs
from constants import ELEVENLABS_API_KEY

ELEVENLABS_VOICE_ID = "21m00Tcm4TlvDq8ikWAM"  # "Rachel"

def play_audio(output_filepath_mp3, output_filepath_wav):
    """Play the audio on this machine (useful when testing from the terminal)."""
    os_name = platform.system()
    try:
        if os_name == "Darwin": #macOS
            subprocess.run(['afplay', output_filepath_mp3])
        elif os_name == "Windows":
            subprocess.run(['powershell', '-c', f'(New-Object Media.SoundPlayer "{output_filepath_wav}").PlaySync();'])
        elif os_name == "Linux":
            subprocess.run(['aplay', output_filepath_wav])
        else:
            raise OSError("Unsupported Operating System")
    except Exception as e:
        print(f"An error occured while trying to play the audio: {e}")

def text_to_speech_with_gtts(input_text, output_filepath_mp3, output_filepath_wav, autoplay=False):
    audioobj = gTTS(
        text=input_text,
        lang="en",
        slow=False
    )

    audioobj.save(output_filepath_mp3)

    sound = AudioSegment.from_mp3(output_filepath_mp3)
    sound.export(output_filepath_wav, format="wav")

    if autoplay:
        play_audio(output_filepath_mp3, output_filepath_wav)

    return output_filepath_mp3

def text_to_speech_with_elevenlabs(input_text, output_filepath_mp3, output_filepath_wav, autoplay=False):
    client = ElevenLabs(api_key=ELEVENLABS_API_KEY)

    audio = client.text_to_speech.convert(
        text=input_text,
        voice_id=ELEVENLABS_VOICE_ID,
        output_format="mp3_22050_32",
        model_id="eleven_turbo_v2"
    )

    save(audio, output_filepath_mp3)

    sound = AudioSegment.from_mp3(output_filepath_mp3)
    sound.export(output_filepath_wav, format="wav")

    if autoplay:
        play_audio(output_filepath_mp3, output_filepath_wav)

    return output_filepath_mp3


if __name__ == "__main__":
    # Quick test: python voice_of_the_doctor.py
    text_to_speech_with_gtts(input_text="Hi, this is Tooba, autoplay testing",
                             output_filepath_mp3="gtts_testing_autoplay.mp3",
                             output_filepath_wav="gtts_testing_autoplay.wav",
                             autoplay=True)
    # text_to_speech_with_elevenlabs(input_text="Hi, this is Tooba, autoplay elevenlabs testing",
    #                                output_filepath_mp3="elevenlabs_testing_autoplay.mp3",
    #                                output_filepath_wav="elevenlabs_testing_autoplay.wav",
    #                                autoplay=True)
