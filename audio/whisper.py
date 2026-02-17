import os
from pathlib import Path
from typing import Optional
from dotenv import load_dotenv
 
load_dotenv()


# ============================================================================
# MP3 to Text Transcription Pipeline
# ============================================================================


def transcribe_audio_with_openai(audio_file: str, language: Optional[str] = None) -> str:
    """
    Transcribe audio file using OpenAI's Whisper API.
    
    Requires: OPENAI_API_KEY in .env file
    
    Args:
        audio_file (str): Path to audio file (mp3, wav, m4a, flac, ogg, webm)
        language (str, optional): Language code (e.g., 'en', 'es'). Auto-detects if None.
    
    Returns:
        str: Transcribed text
    
    Examples:
        >>> text = transcribe_audio_with_openai("audio.wav")
        >>> print(text)
    """
    
    if not os.path.exists(audio_file):
        raise FileNotFoundError(f"Audio file not found: {audio_file}")
    
    try:
        from openai import OpenAI
    except ImportError:
        raise ImportError("openai not installed. Run: pip install openai")
    
    openai_key = os.getenv("OPENAI_API_KEY")
    if not openai_key:
        raise ValueError("OPENAI_API_KEY not found in .env file")
    
    client = OpenAI(api_key=openai_key)
    
    print(f"🎤 Transcribing audio with Whisper API: {audio_file}...")
    
    with open(audio_file, 'rb') as f:
        transcript = client.audio.transcriptions.create(
            model="whisper-1",
            file=f,
            language=language
        )
    
    text = transcript.text
    print(f"✅ Transcription complete ({len(text)} characters)")
    return text


def transcribe_audio_with_google(audio_file: str) -> str:
    """
    Transcribe audio file using Google Generative AI (Gemini).
    
    Requires: GOOGLE_API_KEY in .env file
    
    Args:
        audio_file (str): Path to audio file (mp3, wav, m4a, flac, ogg, webm)
    
    Returns:
        str: Transcribed text
    
    Examples:
        >>> text = transcribe_audio_with_google("audio.wav")
        >>> print(text)
    """
    
    if not os.path.exists(audio_file):
        raise FileNotFoundError(f"Audio file not found: {audio_file}")
    
    try:
        import google.genai as genai
        import base64
    except ImportError:
        raise ImportError("google-genai not installed. Run: pip install google-genai")
    
    google_key = os.getenv("GOOGLE_API_KEY")
    if not google_key:
        raise ValueError("GOOGLE_API_KEY not found in .env file")
    
    print(f"🎤 Transcribing audio with Google Generative AI: {audio_file}...")
    
    # Create client
    client = genai.Client(api_key=google_key)
    
    # Get file extension to determine mime type
    file_ext = Path(audio_file).suffix.lower()
    mime_types = {
        '.mp3': 'audio/mpeg',
        '.wav': 'audio/wav',
        '.m4a': 'audio/mp4',
        '.flac': 'audio/flac',
        '.ogg': 'audio/ogg',
        '.webm': 'audio/webm'
    }
    mime_type = mime_types.get(file_ext, 'audio/mpeg')
    
    # Upload audio file
    print(f"📤 Uploading audio file...")
    response = client.files.upload(file=Path(audio_file))
    file_uri = response.uri
    print(f"✅ File uploaded")
    
    # Transcribe with model
    print(f"🔄 Processing audio with Gemini...")
    
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=[
            "Please transcribe this audio file exactly as spoken. Provide only the transcribed text.",
            file_uri,
        ]
    )
    
    text = response.text
    
    print(f"✅ Transcription complete ({len(text)} characters)")
    return text


def mp3_to_text(audio_file: str, language: Optional[str] = None, 
                save_transcript: bool = True, provider: str = "google") -> dict:
    """
    Transcribe MP3 (or other audio format) to text.
    
    Supported formats: MP3, WAV, M4A, FLAC, OGG, WebM
    
    Args:
        audio_file (str): Path to audio file
        language (str, optional): Language code for transcription (used with OpenAI only)
        save_transcript (bool): Save transcript to text file
        provider (str): Transcription provider - 'google' (default, free tier) or 'openai' (requires key)
    
    Returns:
        dict: Contains 'transcript', 'audio_file'
    
    Examples:
        >>> result = mp3_to_text("meeting.mp3", provider="google")
        >>> print(result['transcript'])
    """
    
    if provider not in ['google', 'openai']:
        raise ValueError("provider must be 'google' or 'openai'")
    
    # Validate file exists
    if not os.path.exists(audio_file):
        raise FileNotFoundError(f"Audio file not found: {audio_file}")
    
    # Transcribe
    print("\n" + "=" * 60)
    print("TRANSCRIBING AUDIO TO TEXT")
    print("=" * 60)
    
    if provider == "google":
        transcript = transcribe_audio_with_google(audio_file)
    else:
        transcript = transcribe_audio_with_openai(audio_file, language)
    
    # Save transcript
    if save_transcript:
        base_name = Path(audio_file).stem
        transcript_file = f"{base_name}_transcript.txt"
        
        with open(transcript_file, 'w', encoding='utf-8') as f:
            f.write(f"Source: {audio_file}\n")
            f.write(f"Provider: {provider}\n")
            f.write("=" * 60 + "\n\n")
            f.write(transcript)
        
        print(f"\n💾 Transcript saved to: {transcript_file}")
    
    return {
        "transcript": transcript,
        "audio_file": audio_file
    }


# ============================================================================
# Audio Analysis with Groq LLM (No Whisper Required)
# ============================================================================

def analyze_audio_with_groq(transcript_text: str, analysis_type: str = "full") -> str:
    """
    Analyze transcribed audio text using Groq LLM.
    
    This works with transcripts from any source (manual input, other services, etc.)
    No Whisper or external transcription service required.
    
    Args:
        transcript_text (str): The transcribed audio text to analyze
        analysis_type (str): Type of analysis - 'summary', 'sentiment', 'keywords', 'extract', 'full'
    
    Returns:
        str: Analysis result from Groq
    
    Examples:
        >>> text = "Your audio transcript here..."
        >>> result = analyze_audio_with_groq(text, analysis_type="summary")
        >>> print(result)
    """
    
    try:
        from langchain_groq import ChatGroq
        from langchain_core.prompts import PromptTemplate
        from langchain_core.output_parsers import StrOutputParser
    except ImportError:
        raise ImportError("langchain-groq not installed. Run: pip install langchain-groq")
    
    model = ChatGroq(model="llama-3.1-8b-instant")
    
    # Define analysis templates
    templates = {
        "summary": "Provide a concise summary of this audio transcript:\n\n{transcript}",
        "sentiment": "Analyze the sentiment (positive/negative/neutral) and explain why:\n\n{transcript}",
        "keywords": "Extract the 5 most important keywords/topics from this audio transcript:\n\n{transcript}",
        "extract": "Extract action items, decisions, and key points from this audio transcript:\n\n{transcript}",
        "full": "Analyze this audio transcript and provide: 1) Summary 2) Key points 3) Sentiment 4) Action items\n\n{transcript}"
    }
    
    template_text = templates.get(analysis_type, templates["full"])
    
    template = PromptTemplate(
        template=template_text,
        input_variables=["transcript"]
    )
    
    parser = StrOutputParser()
    chain = template | model | parser
    
    print(f"🤖 Analyzing with Groq ({analysis_type})...")
    result = chain.invoke({"transcript": transcript_text})
    
    return result


def analyze_from_file(file_path: str, analysis_type: str = "full", save_output: bool = False) -> dict:
    """
    Read transcript from a text file and analyze with Groq.
    
    Args:
        file_path (str): Path to text file containing the transcript
        analysis_type (str): Type of analysis (summary, sentiment, keywords, extract, full)
        save_output (bool): Save results to file
    
    Returns:
        dict: Contains 'transcript' and 'analysis'
    
    Examples:
        >>> results = analyze_from_file("transcript.txt", analysis_type="full", save_output=True)
        >>> print(results['analysis'])
    """
    
    # Validate file exists
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
    
    # Read transcript
    print(f"📖 Reading transcript from: {file_path}...")
    with open(file_path, 'r', encoding='utf-8') as f:
        transcript_text = f.read()
    
    if not transcript_text.strip():
        raise ValueError("File is empty")
    
    print(f"✅ Loaded {len(transcript_text)} characters")
    
    # Analyze with Groq
    print("\n" + "=" * 60)
    print("ANALYZING WITH GROQ")
    print("=" * 60)
    analysis = analyze_audio_with_groq(transcript_text, analysis_type)
    
    print(f"✅ Analysis complete\n")
    print(analysis)
    
    # Optionally save
    if save_output:
        base_name = Path(file_path).stem
        output_file = f"{base_name}_analysis.txt"
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(f"Source File: {file_path}\n")
            f.write(f"Analysis Type: {analysis_type}\n")
            f.write("=" * 60 + "\n\n")
            f.write("TRANSCRIPT:\n")
            f.write("-" * 60 + "\n")
            f.write(transcript_text)
            f.write("\n\n" + "=" * 60 + "\n\n")
            f.write("ANALYSIS:\n")
            f.write("-" * 60 + "\n")
            f.write(analysis)
        
        print(f"\n💾 Results saved to: {output_file}")
    
    return {
        "transcript": transcript_text,
        "analysis": analysis
    }


if __name__ == "__main__":
    # ========== CONVERT MP3 TO TEXT WITH GOOGLE GENERATIVE AI ==========
    
    audio_file = "test2.mp3"  # Replace with your MP3 file
    
    try:
        # Transcribe MP3 → Text with Google Gemini
        result = mp3_to_text(
            audio_file=audio_file,
            provider="openai",  # Use Google Generative AI (default, free tier)
            save_transcript=True  # Save to text file
        )
        
        print("\n" + "=" * 60)
        print("TRANSCRIPT")
        print("=" * 60)
        print(result['transcript'][:500] + "..." if len(result['transcript']) > 500 else result['transcript'])
        
        # ========== OPTIONAL: ANALYZE WITH GROQ ==========
        print("\n" + "=" * 60)
        print("ANALYZE WITH GROQ (Optional)")
        print("=" * 60)
        analysis = analyze_audio_with_groq(result['transcript'], analysis_type="summary")
        print(analysis)
        
    except FileNotFoundError as e:
        print(f"❌ File Error: {e}")
        print(f"   Make sure '{audio_file}' exists in the current directory")
    except Exception as e:
        print(f"❌ Error: {e}")
        print("\nMake sure GOOGLE_API_KEY is in your .env file")
