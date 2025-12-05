from celery import shared_task
from .ai_loader import TranslatorEngine


@shared_task
def perform_translation(text, source_lang, target_lang):
    try:
        translator = TranslatorEngine.get_instance()
        result_text = translator.translate(text, source_lang, target_lang)
        
        return {
            "status": "success",
            "original": text,
            "translated": result_text,
            "source": source_lang,
            "target": target_lang,
        }
    except Exception as e:
        return {"status": "error", "error": str(e)}
    

