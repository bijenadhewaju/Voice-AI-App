# VoiceAI - Speech to Text to AI Response

A voice-based AI assistant application that:
1. **Records audio** from your microphone
2. **Transcribes speech** to text using OpenAI Whisper
3. **Processes text** with Groq's LLM (Llama 3.3 70B)
4. **Generates audio response** using Google Text-to-Speech (gTTS)

## Features

✅ Real-time audio recording with adjustable duration  
✅ Accurate speech-to-text transcription (Whisper AI)  
✅ Fast AI response generation (Groq API)  
✅ Natural text-to-speech conversion  
✅ Web-based UI with Gradio  
✅ No FFmpeg dependency (uses scipy and librosa for audio)  

## Installation

### Prerequisites
- Python 3.8 or higher
- A Groq API key (get it free at [groq.com](https://console.groq.com))
- Microphone connected to your computer

### Setup Instructions

1. **Clone or download the project**
   ```bash
   cd VoiceAI
   ```

2. **Create a virtual environment** (Optional but recommended)
   ```bash
   python -m venv voiceai_env
   ```

3. **Activate the virtual environment**
   
   **Windows (Command Prompt):**
   ```bash
   voiceai_env\Scripts\activate.bat
   ```
   
   **Windows (PowerShell):**
   ```bash
   voiceai_env\Scripts\Activate.ps1
   ```
   
   **Mac/Linux:**
   ```bash
   source voiceai_env/bin/activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Set up environment variables**
   
   Create a `.env` file in the project root directory:
   ```
   GROQ_API_KEY=your_groq_api_key_here
   ```
   
   Replace `your_groq_api_key_here` with your actual Groq API key from https://console.groq.com

## Usage

1. **Start the application**
   ```bash
   python app.py
   ```

2. **Open the web interface**
   - Copy the URL shown in terminal: `http://127.0.0.1:7861`
   - Paste it in your web browser

3. **Record and Get Response**
   - Set the recording duration (in seconds)
   - Click the **Record** button
   - Speak into your microphone
   - Wait for the AI to process and generate a response
   - View the transcribed text and AI response
   - Listen to the audio response

## API Keys

### Getting a Groq API Key
1. Visit [console.groq.com](https://console.groq.com)
2. Sign up for a free account
3. Navigate to API Keys section
4. Create a new API key
5. Add it to your `.env` file

## File Structure

```
VoiceAI/
├── app.py                    # Main application file
├── requirements.txt          # Python dependencies
├── README.md                # This file
├── .env                     # Environment variables (create this)
├── voiceai_env/             # Virtual environment (created during setup)
├── recorded.wav             # Recorded audio (generated during runtime)
└── output.mp3               # Generated audio response (generated during runtime)
```

## Troubleshooting

### Issue: "GROQ_API_KEY not found!"
**Solution:** Make sure you have created a `.env` file with your API key:
```
GROQ_API_KEY=your_key_here
```

### Issue: "ModuleNotFoundError: No module named 'whisper'"
**Solution:** Reinstall dependencies:
```bash
pip install -r requirements.txt
```

### Issue: No audio input detected
**Solution:** 
- Check that your microphone is connected and working
- Adjust microphone volume
- Speak clearly and loud enough during recording

### Issue: Server won't start
**Solution:** Make sure port 7861 is not in use:
```bash
# Windows: Find process using port 7861
netstat -ano | findstr :7861

# Kill the process
taskkill /PID <PID> /F
```

## System Requirements

- **OS:** Windows, Mac, or Linux
- **RAM:** 4GB minimum (8GB recommended)
- **Disk Space:** 3-4GB for Whisper model + dependencies
- **Internet:** Required for Groq API calls and model downloads

## Technologies Used

- **[OpenAI Whisper](https://github.com/openai/whisper)** - Speech-to-text transcription
- **[Groq API](https://groq.com)** - Fast LLM inference (Llama 3.3 70B)
- **[Gradio](https://gradio.app)** - Web UI framework
- **[gTTS](https://github.com/pndurette/gTTS)** - Text-to-speech synthesis
- **[Librosa](https://librosa.org)** - Audio processing
- **[SoundDevice](https://github.com/spatialaudio/python-sounddevice)** - Audio recording

## Configuration

### Model Settings (in `app.py`)

- **Whisper Model:** `tiny.en` (lightweight, fast)
  - Options: `tiny.en`, `small.en`, `medium.en`, `large`
  - Larger models are more accurate but slower

- **LLM Model:** `llama-3.3-70b-versatile`
  - Can be changed to other Groq-supported models

- **TTS Language:** English (`lang='en'`)

## Performance Notes

- **First run:** May take 1-2 minutes to download Whisper model (~1.5GB)
- **Recording:** Audio is recorded at 16kHz (16-bit)
- **Transcription:** ~5-10 seconds for 5 seconds of audio
- **LLM Response:** ~1-2 seconds on average
- **TTS Generation:** ~2-3 seconds

## License

This project is open source and available under the MIT License.

## Support

For issues or questions:
1. Check the Troubleshooting section above
2. Review error messages in the terminal
3. Check [Groq Documentation](https://console.groq.com/docs)
4. Check [Gradio Documentation](https://gradio.app)

## Future Enhancements

- [ ] Support for multiple languages
- [ ] Save conversation history
- [ ] Custom system prompts
- [ ] Real-time transcription display
- [ ] Multiple voice options for TTS
- [ ] API endpoint for integration
- [ ] Docker containerization

---

**Happy voice chatting with VoiceAI!** 🎤🤖
