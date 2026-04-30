import os
import subprocess
import whisper
import gradio as gr
import torch
import sounddevice as sd
import scipy.io.wavfile as wav
import scipy.signal
import numpy as np
import librosa
from groq import Groq
from gtts import gTTS
from dotenv import load_dotenv
import warnings

# Suppress unnecessary warnings (especially from libraries like torch or TTS)
warnings.filterwarnings("ignore", category=UserWarning)

# Load environment variables from .env file
# This is used to securely store API keys
load_dotenv()

# Fetch GROQ API key from environment variables
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# If API key is missing, raise an error immediately
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found!")

# Load Whisper model for speech-to-text
# "tiny.en" is lightweight and faster but less accurate than larger models
print("Loading Whisper...")
model = whisper.load_model("tiny.en")
print("Whisper loaded!")

# Load Text-to-Speech model
# fast_pitch is a lightweight TTS model for generating audio responses


# Initialize Groq client for LLM API communication
client = Groq(api_key=GROQ_API_KEY)

print("System ready!")

# Function to send text input to Groq API and get AI response
def groq_api(text):
    chat_completion = client.chat.completions.create(
        messages=[
            # System prompt defines assistant behavior
            {"role": "system", "content": "You are a helpful voice assistant. Keep responses concise, max 2-3 sentences."},
            
            # User input text
            {"role": "user", "content": text}
        ],
        # Model used for generating response
        model="llama-3.3-70b-versatile"
    )
    
    # Return generated response text
    return chat_completion.choices[0].message.content

# Function to load audio without requiring FFmpeg
def load_audio_safe(audio_file):
    """Load audio file using scipy and resample to 16kHz for Whisper"""
    try:
        # Load WAV file using scipy
        sr, audio_data = wav.read(audio_file)
        
        # Convert to float32 and normalize to [-1, 1] range
        if audio_data.dtype == np.int16:
            audio_float = audio_data.astype(np.float32) / np.iinfo(np.int16).max
        elif audio_data.dtype == np.float32:
            audio_float = audio_data
        else:
            audio_float = audio_data.astype(np.float32)
        
        # Resample to 16kHz if needed (Whisper expects 16kHz)
        if sr != 16000:
            audio_float = librosa.resample(audio_float, orig_sr=sr, target_sr=16000)
            sr = 16000
        
        # Ensure mono
        if len(audio_float.shape) > 1:
            audio_float = np.mean(audio_float, axis=1)
        
        return audio_float
    except Exception as e:
        print(f"Error loading audio: {e}")
        return None

# Function to record audio, transcribe it, generate response, and convert to speech
def record_and_transcribe(duration):
    duration = int(duration)   # Ensure duration is integer
    fs = 16000                 # Sampling rate (16kHz is standard for speech)

    print(f"Recording for {duration} seconds...")
    
    # Record audio from microphone
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='int16')
    sd.wait()  # Wait until recording is finished
    
    print("Recording done!")

    # Save recorded audio as WAV file
    wav.write("recorded.wav", fs, recording)

    # Load audio without FFmpeg dependency
    audio_data = load_audio_safe("recorded.wav")
    
    if audio_data is None:
        return ("Error loading audio file.", "", "recorded.wav", None)

    # Convert speech to text using Whisper with loaded audio array
    try:
        audio_to_text = model.transcribe(audio_data, language="en")["text"].strip()
    except Exception as e:
        print(f"Transcription error: {e}")
        return (f"Transcription failed: {str(e)}", "", "recorded.wav", None)

    # Handle case where speech is not detected properly
    if not audio_to_text:
        return ("Could not understand. Speak clearly.", "", "recorded.wav", None)

    # Send transcribed text to Groq LLM
    response = groq_api(audio_to_text)

    # Convert AI response text to speech and save as audio file
    audio_path = "output.mp3"
    tts = gTTS(text=response, lang='en')
    tts.save(audio_path)

    # Return all outputs to Gradio UI
    return (audio_to_text, response, "recorded.wav", audio_path)

# Create Gradio interface for user interaction
print("\nLaunching Gradio...")

with gr.Blocks(title="Speech to Text to AI Response") as demo:
    
    # Title and instructions
    gr.Markdown("# Speech to Text to AI Response")
    gr.Markdown("Set duration, click Record, wait, then see the result.")

    # Slider for selecting recording duration
    duration_slider = gr.Slider(
        minimum=2,
        maximum=15,
        value=5,
        step=1,
        label="Recording Duration (seconds)"
    )


    # Button to trigger recording and processing
    record_btn = gr.Button("Click to Record", variant="primary")

    # Row to display audio files
    with gr.Row():
        recorded_audio = gr.Audio(label="Recorded Voice", interactive=False)
        output_audio = gr.Audio(label="AI Response Audio", interactive=False)

    # Row to display text outputs
    with gr.Row():
        speech_text = gr.Textbox(label="Speech to Text")
        groq_response = gr.Textbox(label="Response from Groq")

    # Define button click behavior
    record_btn.click(
        fn=record_and_transcribe,                 # Function to execute
        inputs=[duration_slider],                 # Input from slider
        outputs=[speech_text, groq_response, recorded_audio, output_audio]  # Outputs to UI
    )

# Launch the Gradio app locally
demo.launch(server_name="127.0.0.1", server_port=7861, show_error=True)