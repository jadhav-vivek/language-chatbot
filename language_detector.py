from langdetect import detect
import logging

def detect_language(text: str) -> str:
    """Detects the language of a given text. Returns 'en' as fallback."""
    if not text or not text.strip():
        return "en"
    
    try:
        return detect(text)
    except Exception as e:
        logging.warning(f"Language detection failed for text '{text}': {e}")
        return "en"
