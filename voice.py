import os
from gtts import gTTS
import uuid

def generate_voice(text, language):
    """Generate voice audio from text"""
    try:
        # Create static directory if not exists
        os.makedirs("static", exist_ok=True)
        
        # Map language codes
        lang_map = {
            "en": "en",
            "hi": "hi",
            "od": "or",  # Odia
            "te": "te"   # Telugu
        }
        
        lang = lang_map.get(language, "en")
        
        # Generate unique filename
        filename = f"output_{uuid.uuid4().hex[:8]}.mp3"
        filepath = os.path.join("static", filename)
        
        # Generate speech
        tts = gTTS(text=text, lang=lang, slow=False)
        tts.save(filepath)
        
        return filename
    except Exception as e:
        print("Voice generation error:", e)
        return None
