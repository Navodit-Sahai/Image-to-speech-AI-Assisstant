# 📚 Study Buddy - AI Tutor for College Students

> **Your personal AI tutor that sees, listens, and explains**

An intelligent multimodal AI study assistant designed for college students (1st & 2nd year). Ask questions using your voice, upload images of notes/diagrams/code, and get clear explanations with voice responses. Perfect for understanding concepts, solving math problems, debugging code, and analyzing diagrams.

![Python Version](https://img.shields.io/badge/python-3.8+-blue)
![Gradio](https://img.shields.io/badge/Gradio-Latest-orange)
![Groq](https://img.shields.io/badge/Groq-Powered-green)
![License](https://img.shields.io/badge/license-MIT-green)

## 🌟 Features

- **🎤 Voice Input**: Ask questions using your microphone (hands-free learning)
- **👁️ Vision AI**: Upload images of notes, diagrams, code, or math problems
- **🧠 Multimodal Understanding**: Combines vision and text to understand context
- **📝 Clear Explanations**: Get step-by-step solutions and concept breakdowns
- **🔊 Voice Responses**: Listen to answers (supports gTTS and ElevenLabs)
- **🖼️ Image Analysis**: Analyze diagrams, flowcharts, circuit diagrams, and more
- **💻 Code Debugging**: Get help with programming errors and explanations
- **📐 Math Solver**: Solve equations and integration problems with working shown
- **🎯 Student-Focused**: Tailored for 1st and 2nd year college curriculum
- **🌐 Easy Interface**: Simple Gradio web UI, no technical knowledge required

## 🎯 Use Cases

### For Students
- **Math Problems**: Upload equations and get step-by-step solutions
- **Programming Help**: Debug code errors and understand concepts
- **Note Summarization**: Get concise summaries of handwritten notes
- **Diagram Analysis**: Understand flowcharts, circuit diagrams, ER diagrams
- **Quick Explanations**: Ask "What is this?" about any concept
- **Study Sessions**: Voice-based Q&A for hands-free studying

### Subject Areas
- 📐 Mathematics (Calculus, Algebra, Geometry)
- 💻 Programming (Python, Java, C++, Data Structures)
- 🔌 Electronics & Circuits
- 📊 Data Structures & Algorithms
- 🗃️ Databases & ER Diagrams
- 🌐 Computer Networks
- ⚙️ Operating Systems

## 🏗️ Architecture

```
Voice Input → Speech-to-Text → Multimodal LLM → Text Response → Text-to-Speech
                ↓                      ↓                              ↓
            Whisper V3      Llama 3.2 Vision (11B)            gTTS/ElevenLabs
                                       ↑
                                  Image Input
                                  (Base64 Encoded)
```

## 🛠️ Tech Stack

- **Frontend**: Gradio (Web UI)
- **Speech-to-Text**: Groq Whisper Large V3
- **Vision AI**: Groq Llama 3.2 11B Vision Preview
- **Text-to-Speech**: gTTS (Google) / ElevenLabs (Premium)
- **Audio Processing**: PyAudio, pydub, SpeechRecognition
- **Image Processing**: Base64 encoding

## 📋 Prerequisites

- Python 3.8 or higher
- ffmpeg (for audio processing)
- Microphone (for voice input)
- Groq API Key (required)
- ElevenLabs API Key (optional, for premium voice)

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Navodit-Sahai/Image-to-speech-AI-Assisstant.git
cd Image-to-speech-AI-Assisstant
```

### 2. Install System Dependencies

**Windows:**
1. Download ffmpeg from [ffmpeg.org](https://ffmpeg.org/download.html)
2. Extract and add to system PATH
3. Update path in `voice_pat.py` if needed:
   ```python
   os.environ["PATH"] += os.pathsep + r"C:\Your\FFmpeg\Path\bin"
   ```

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install ffmpeg portaudio19-dev
```

**macOS:**
```bash
brew install ffmpeg portaudio
```

### 3. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Keys

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_groq_api_key_here
ELEVENLABS_API_KEY=your_elevenlabs_api_key_here  # Optional
```

**Get Your API Keys:**
- Groq API: [console.groq.com](https://console.groq.com)
- ElevenLabs API: [elevenlabs.io](https://elevenlabs.io) (optional, for premium voice)

## 🎮 Usage

### Running the Application

```bash
python gradio_app.py
```

The Gradio interface will launch at `http://localhost:7860`

### How to Use

1. **Click the microphone icon** to record your question
2. **Upload an image** (optional) - notes, diagrams, code, or math problems
3. **Click Submit** to process
4. **Get three outputs**:
   - Your transcribed question
   - AI tutor's written answer
   - Voice response (auto-plays)

### Example Queries

**With Image:**
- "What is this diagram showing?" (upload flowchart)
- "Solve this integration problem" (upload math equation)
- "Explain this code" (upload code screenshot)
- "What's wrong with this circuit?" (upload circuit diagram)

**Without Image:**
- "Explain binary search algorithm"
- "What is the difference between stack and queue?"
- "How do I solve quadratic equations?"

## 📂 Project Structure

```
study-buddy-ai-tutor/
├── gradio_app.py           # Main Gradio application
├── brain.py                # Vision AI and image processing
├── voice_pat.py            # Speech-to-text (audio recording + transcription)
├── voice_doc.py            # Text-to-speech (response generation)
├── requirements.txt        # Python dependencies
├── .env                    # API keys (create this)
└── README.md              # This file
```

## 🔧 Components Explained

### 1. **brain.py** - Vision AI Module
```python
encode_image()              # Converts image to base64
analyze_image_with_query()  # Sends image + query to Llama Vision
```

### 2. **voice_pat.py** - Speech-to-Text Module
```python
record_audio()              # Records from microphone
transcribe_with_groq()      # Converts speech to text using Whisper
```

### 3. **voice_doc.py** - Text-to-Speech Module
```python
text_to_speech_with_gtts()        # Free Google TTS
text_to_speech_with_elevenlabs()  # Premium ElevenLabs TTS
```

### 4. **gradio_app.py** - Main Application
- Orchestrates all components
- Handles Gradio interface
- Manages input/output flow

## 🎨 Customization

### Change Voice Provider

**Using Google TTS (Free):**
```python
study_voice_response = text_to_speech_with_gtts(
    input_text=study_response,
    output_filepath="final.mp3"
)
```

**Using ElevenLabs (Premium):**
```python
study_voice_response = text_to_speech_with_elevenlabs(
    input_text=study_response,
    output_filepath="final.mp3"
)
```

### Modify System Prompt

Edit the `system_prompt` in `gradio_app.py` to customize the AI's behavior:

```python
system_prompt = """You are a smart and friendly study assistant...
Add your custom instructions here...
"""
```

### Change Voice Settings

**For gTTS:**
```python
tts = gTTS(text=input_text, lang="en", slow=False)  # Change lang or slow
```

**For ElevenLabs:**
```python
audio = client.generate(
    text=input_text,
    voice="Aria",  # Try: "Adam", "Antoni", "Arnold", etc.
    model="eleven_turbo_v2"  # Or "eleven_multilingual_v2"
)
```

## 🔍 Advanced Features

### Recording Settings

Adjust recording parameters in `voice_pat.py`:

```python
record_audio(
    file_path=audio_filepath,
    timeout=20,              # Max wait time for speech start
    phrase_time_limit=None   # Max recording duration
)
```

### Image Processing

Supports multiple image formats:
- JPEG/JPG
- PNG
- BMP
- TIFF

## 🐛 Troubleshooting

### "GROQ_API_KEY is not set"
**Solution:** Create `.env` file with your Groq API key

### "No module named 'pyaudio'"
**Windows:**
```bash
pip install pipwin
pipwin install pyaudio
```

**Linux/Mac:**
```bash
sudo apt-get install portaudio19-dev  # Linux
brew install portaudio                # Mac
pip install pyaudio
```

### "ffmpeg not found"
**Solution:** Install ffmpeg and add to system PATH (see Installation section)

### Microphone not working
**Solution:**
- Check microphone permissions in system settings
- Verify microphone is default audio input device
- Test with: `python -m speech_recognition`

### Audio playback issues
**Solution:**
- Ensure audio drivers are installed
- Check system volume settings
- For Windows, ensure PowerShell can access Media.SoundPlayer

### Poor transcription quality
**Solutions:**
- Speak clearly and slowly
- Reduce background noise
- Adjust microphone closer to mouth
- Increase `duration` in `adjust_for_ambient_noise()`

## ⚡ Performance Tips

1. **Internet Connection**: Stable connection required for API calls
2. **Image Quality**: Higher resolution images = better analysis
3. **Audio Quality**: Clear audio = better transcription
4. **Microphone**: Use external mic for best results

## 🔒 Security & Privacy

- ⚠️ Never commit `.env` file with API keys
- 🔐 API keys are loaded via environment variables
- 🗑️ Audio/image files are processed locally
- 📡 Only text/audio sent to APIs for processing
- 🔒 No data stored on external servers

## 💰 Cost Considerations

### Free Tier
- **Groq**: Generous free tier for both Whisper and Llama Vision
- **gTTS**: Completely free

### Paid Options
- **ElevenLabs**: Premium voice quality ($5-$99/month)
- Check current pricing at respective provider websites

## 🤝 Contributing

Contributions welcome! Areas for improvement:

1. Multi-language support
2. PDF/document processing
3. Conversation history
4. Study progress tracking
5. Flashcard generation
6. Practice problem generation

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Author

**Navodit Sahai**
- GitHub: [@Navodit-Sahai](https://github.com/Navodit-Sahai)
- Email: sahainavodit781@gmail.com

## 🙏 Acknowledgments

- [Groq](https://groq.com/) for fast LLM inference and vision AI
- [Gradio](https://gradio.app/) for the simple UI framework
- [ElevenLabs](https://elevenlabs.io/) for premium text-to-speech
- [Google TTS](https://pypi.org/project/gTTS/) for free voice synthesis
- [OpenAI Whisper](https://openai.com/research/whisper) for speech recognition

## 📞 Support

For issues or questions:
1. Open an issue on GitHub
2. Check the troubleshooting section
3. Contact the maintainer

## 🗺️ Roadmap

- [ ] Support for multiple languages (Hindi, Spanish, etc.)
- [ ] PDF and document analysis
- [ ] Conversation history and context retention
- [ ] Study progress tracking dashboard
- [ ] Flashcard generation from notes
- [ ] Practice problem generator
- [ ] Integration with note-taking apps
- [ ] Mobile app version
- [ ] Collaborative study sessions
- [ ] Exam preparation mode
- [ ] Subject-specific knowledge bases
- [ ] Handwriting recognition improvements

## 📚 Example Use Cases

### Math Problem Solving
```
Voice: "Solve this integration problem"
Image: [Photo of ∫x² dx from 0 to 5]
Response: Step-by-step solution with working
```

### Code Debugging
```
Voice: "What's wrong with this code?"
Image: [Screenshot of Python code with error]
Response: Error explanation and fix suggestions
```

### Diagram Analysis
```
Voice: "Explain this flowchart"
Image: [Flowchart diagram]
Response: Step-by-step walkthrough of the process
```

### Concept Explanation
```
Voice: "Explain binary search trees"
Image: [Optional: BST diagram]
Response: Clear explanation with examples
```

---

⭐ If this project helps you study better, please give it a star on GitHub!

**Happy Learning! 📚✨**
