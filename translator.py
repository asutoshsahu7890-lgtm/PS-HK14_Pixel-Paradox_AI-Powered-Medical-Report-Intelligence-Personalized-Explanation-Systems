import json
import re

def translate_text(results, language):

    with open("translations.json", "r", encoding="utf-8") as f:
        translations = json.load(f)

    if language not in ["en", "hi", "od", "te"]:
        language = "en"

    for item in results:
        key = item.get("translation_key")
        if key in translations:
            item["explanation"] = translations[key].get(language, translations[key]["en"])
        else:
            # Fallback if key not found in translations
            status = item.get("status", "Normal")
            item["explanation"] = f"Your {item.get('test', 'test result')} is {status}."

    return results


def translate_single(text, target_language):
    """Translate a single text string to the target language"""
    if not text:
        return ""
    
    # Simple translation mapping for common health summary terms
    translations = {
        "hi": {
            "Great news! All your test results are within normal range. Keep up the good work with your healthy lifestyle!": "शुभ समाचार! आपके सभी परीक्षण परिणाम सामान्य सीमा में हैं। अपने स्वस्थ जीवनशैली को जारी रखें!",
            "You have": "आपके",
            "test result(s) that need attention. Please consult a doctor immediately for:": "परीक्षा परिणाम हैं जिन पर ध्यान देने की आवश्यकता है। कृपया तुरंत डॉक्टर से परामर्श लें:",
            "test result(s) slightly outside normal range. Follow the recommendations below to improve your health.": "परीक्षा परिणाम सामान्य सीमा से थोड़ा बाहर हैं। अपने स्वास्थ्य में सुधार के लिए नीचे दिए गए सुझावों का पालन करें।",
            "Consult a doctor": "डॉक्टर से परामर्श लें"
        },
        "en": {}
    }
    
    # Check if we have a direct translation
    if target_language in translations and text in translations[target_language]:
        return translations[target_language][text]
    
    # For now, return original text if no translation found
    # In production, you would use a proper translation API
    return text
