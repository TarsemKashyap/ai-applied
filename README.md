# ai-applied

A comprehensive AI and LangChain project demonstrating integration with multiple AI services including OpenAI Whisper, LangChain chains, output parsers, and FastAPI for building intelligent applications.

**Reference:** [LangChain Youtube Tutorial](https://youtu.be/u28R-YD1zJY?si=ckXXDuCAHK9Uw60A)

---

## Table of Contents
- [Project Overview](#project-overview)
- [Prerequisites](#prerequisites)
- [Fresh Setup Instructions](#fresh-setup-instructions)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [Running Examples](#running-examples)
- [Dependencies](#dependencies)

---

## Project Overview

This project includes:
- **LangChain Chains & Output Parsers** - JSON and Pydantic-based output parsing
- **OpenAI Whisper** - Audio-to-text transcription
- **FastAPI** - RESTful API endpoints with Pydantic models
- **Groq Integration** - LLM powered by Groq's fast inference

---

## Prerequisites

Before starting, ensure you have:
- **Python 3.9+** installed
- **pip** (Python package manager)
- **Git** (for version control)
- **API Keys:**
  - Groq API Key (free from [Groq Console](https://console.groq.com))
  - (Optional) OpenAI API Key for additional features

---

## Fresh Setup Instructions

### 1. Clone or Download the Repository
```powershell
cd D:\Repo
git clone <repository-url> ai-applied
cd ai-applied
```

### 2. Create a Python Virtual Environment
```powershell
# Create venv
python -m venv .venv

# Activate venv
# On Windows:
.\.venv\Scripts\Activate.ps1

# On macOS/Linux:
# source .venv/bin/activate
```

If you get an execution policy error, run:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### 3. Install Dependencies
```powershell
# Upgrade pip first
python -m pip install --upgrade pip

# Install all required packages
pip install -r requirements.txt
```

**Core dependencies:**
- `langchain` - LLM orchestration framework
- `langchain-groq` - Groq integration for LangChain
- `langchain-core` - Core LangChain utilities
- `pydantic` - Data validation using Python type hints
- `python-dotenv` - Load environment variables from .env
- `openai-whisper` - Audio transcription
- `fastapi` - Web framework for APIs
- `uvicorn` - ASGI server for FastAPI

### 4. Configure Environment Variables
Create a `.env` file in the project root:
```
GROQ_API_KEY=your_groq_api_key_here
```

Replace `your_groq_api_key_here` with your actual Groq API key from [console.groq.com](https://console.groq.com).

**Example `.env` file:**
```env
GROQ_API_KEY=gsk_your_actual_key_here
```

### 5. Verify Installation
```powershell
# Test Python and venv
python --version

# Test imports
python -c "import langchain; import whisper; import fastapi; print('All packages installed successfully!')"
```

---

## Project Structure

```
ai-applied/
├── audio/
│   └── whisper.py                 # OpenAI Whisper audio transcription
├── chain/
│   └── outputparser/
│       └── stroutput.py           # LangChain output parsing examples
├── module/
│   ├── api/
│   │   └── student.py             # Student API endpoints
│   ├── model/
│   │   └── student-model.py       # Pydantic models for Student data
│   └── main.py                    # FastAPI application entry point
├── .env                           # Environment variables (create this)
├── .github/
│   └── copilot-instructions.md    # AI agent instructions
├── requirements.txt               # Python dependencies
└── README.md                      # This file
```

---

## Configuration

### Environment Variables
The project uses a `.env` file for configuration. Create it in the project root:

```env
GROQ_API_KEY=your_key_here
```

Load environment variables in Python:
```python
from dotenv import load_dotenv
import os

load_dotenv()
groq_key = os.getenv('GROQ_API_KEY')
```

---

## Running Examples

### Example 1: Audio Transcription with Whisper
```powershell
cd audio
python whisper.py
```

Edit `whisper.py` to specify your audio file path. Supports: MP3, WAV, M4A, FLAC, OGG, WebM

### Example 2: LangChain Output Parsing
```powershell
cd chain/outputparser
python stroutput.py
```

This demonstrates:
- JSON output parsing
- Pydantic model validation
- Structured LLM responses

### Example 3: FastAPI Server (Coming Soon)
```powershell
cd module
uvicorn main:app --reload
```

Visit `http://localhost:8000/docs` to view interactive API documentation.

---

## Dependencies

**Create `requirements.txt` in project root:**

```txt
langchain==0.1.0
langchain-groq==0.1.0
langchain-core==0.1.0
pydantic==2.5.0
python-dotenv==1.0.0
openai-whisper==20231117
fastapi==0.104.0
uvicorn==0.24.0
requests==2.31.0
```

Install all at once:
```powershell
pip install -r requirements.txt
```

---

## Troubleshooting

### Python Autocomplete Not Working
- Install Python extension in VS Code
- Install Pylance for better IntelliSense
- Select correct Python interpreter (venv)

### GROQ_API_KEY Not Found
- Verify `.env` file exists in project root
- Check key is correctly formatted
- Reload terminal/IDE after creating `.env`

### Module Not Found Errors
- Ensure venv is activated
- Run `pip install -r requirements.txt` again
- Check Python version (3.9+)

### Audio Transcription Errors
- Verify audio file path is correct
- Supported formats: MP3, WAV, M4A, FLAC, OGG, WebM
- Check disk space for large audio files

---

## Next Steps

1. ✅ Complete setup using the instructions above
2. 📝 Explore example scripts in `chain/` and `audio/` directories
3. 🚀 Build your own LangChain chains
4. 📡 Create custom FastAPI endpoints
5. 🎤 Integrate Whisper for audio processing

---

## Additional Resources

- [LangChain Documentation](https://python.langchain.com/)
- [Groq Console](https://console.groq.com)
- [OpenAI Whisper](https://github.com/openai/whisper)
- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [Pydantic Docs](https://docs.pydantic.dev/)

---

**Happy coding! 🚀**