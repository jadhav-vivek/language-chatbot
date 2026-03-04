from deep_translator import GoogleTranslator
import logging

def translate_to_english(text: str) -> str:
    """Translates the given text into English."""
    if not text or not text.strip():
        return text
    try:
        return GoogleTranslator(source='auto', target='en').translate(text)
    except Exception as e:
        logging.error(f"Translation to English failed: {e}")
        return text

def translate_to_original(text: str, lang: str) -> str:
    """Translates the text back into the target language."""
    if not text or not text.strip() or lang == 'en':
        return text
    try:
        return GoogleTranslator(source='auto', target=lang).translate(text)
    except Exception as e:
        logging.error(f"Translation to {lang} failed: {e}")
        return text