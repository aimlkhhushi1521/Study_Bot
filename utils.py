"""
Utility functions for the Personal AI Agent.
Includes environment validation, image processing, and TTS/STT support.
"""

import os
from dotenv import load_dotenv
from PIL import Image
import base64
import io


def load_environment():
    """
    Load environment variables from .env file.
    Returns True if successful, False otherwise.
    """
    load_dotenv()
    return True


def validate_api_key():
    """
    Check if GROQ_API_KEY is set in environment variables.
    Returns the API key if found, None otherwise.
    """
    api_key = os.getenv("GROQ_API_KEY")
    return api_key


def setup_environment():
    """
    Complete environment setup.
    Returns API key if valid, raises error if missing.
    """
    load_environment()
    api_key = validate_api_key()
    
    if not api_key:
        raise ValueError(
            "GROQ_API_KEY not found! Please create a .env file with your Groq API key.\n"
            "Get your key from: https://console.groq.com/keys"
        )
    
    return api_key


def process_image(image_file):
    """
    Process an uploaded image file and return it as base64 encoded string.
    
    Args:
        image_file: Streamlit uploaded file object
    
    Returns:
        str: Base64 encoded image string
    """
    try:
        # Read the image
        image = Image.open(image_file)
        
        # Convert to RGB if necessary
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # Resize if too large (max 1024x1024)
        max_size = (1024, 1024)
        image.thumbnail(max_size, Image.Resampling.LANCZOS)
        
        # Convert to base64
        buffered = io.BytesIO()
        image.save(buffered, format="JPEG", quality=85)
        img_base64 = base64.b64encode(buffered.getvalue()).decode()
        
        return img_base64
    except Exception as e:
        raise Exception(f"Error processing image: {str(e)}")


def analyze_image_with_groq(image_file, user_query, api_key):
    """
    Analyze an image using a vision model (OpenAI still needed for image analysis).
    
    Note: Groq doesn't support vision models yet, so we keep OpenAI for this feature only.
    
    Args:
        image_file: Streamlit uploaded file object
        user_query: User's question about the image
        api_key: OpenAI API key
    
    Returns:
        str: Analysis result from vision model
    """
    try:
        from openai import OpenAI
        
        # Process image to base64
        img_base64 = process_image(image_file)
        
        # Initialize OpenAI client (still needed for vision)
        client = OpenAI(api_key=api_key)
        
        # Default query if none provided
        if not user_query or user_query.strip() == "":
            user_query = "Describe this image in detail."
        
        # Call GPT-4 Vision API (OpenAI still required for this feature)
        response = client.chat.completions.create(
            model="gpt-4-vision-preview",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": user_query},
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{img_base64}"
                            }
                        }
                    ]
                }
            ],
            max_tokens=500
        )
        
        return response.choices[0].message.content
    except Exception as e:
        raise Exception(f"Error analyzing image: {str(e)}")


def text_to_speech(text, output_file="response.mp3"):
    """
    Convert text to speech using gTTS (Google Text-to-Speech).
    
    Args:
        text: Text to convert
        output_file: Output audio file path
    
    Returns:
        str: Path to the audio file
    """
    try:
        from gtts import gTTS
        
        tts = gTTS(text=text, lang='en', slow=False)
        tts.save(output_file)
        return output_file
    except Exception as e:
        print(f"Text-to-speech error: {str(e)}")
        return None


def speech_to_text(audio_file):
    """
    Convert speech to text using OpenAI's Whisper API.
    
    Args:
        audio_file: Audio file object
    
    Returns:
        str: Transcribed text
    """
    try:
        from openai import OpenAI
        
        api_key = validate_api_key()
        if not api_key:
            raise ValueError("API key not found")
        
        client = OpenAI(api_key=api_key)
        
        # Transcribe audio
        transcript = client.audio.transcriptions.create(
            model="whisper-1",
            file=audio_file
        )
        
        return transcript.text
    except Exception as e:
        print(f"Speech-to-text error: {str(e)}")
        return None
