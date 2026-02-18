from googletrans import Translator, LANGUAGES

def TransLate(text: str, lang: str):
    """
    Перекладає текст на задану мову.
    Повертає перекладений текст або повідомлення про помилку.
    """
    try:
        translator = Translator()
        # Перевірка, чи lang є кодом або назвою, виконується самою бібліотекою,
        # але краще передавати код мови (dest).
        # Спробуємо знайти код, якщо передана назва.
        dest_lang = lang
        
        # Якщо введено назву мови (наприклад "English"), шукаємо її код
        for code, name in LANGUAGES.items():
            if name.lower() == lang.lower():
                dest_lang = code
                break
        
        result = translator.translate(text, dest=dest_lang)
        return result.text
    except Exception as e:
        return f"Error: {str(e)}"

def LangDetect(text: str):
    """
    Визначає мову тексту та рівень довіри (confidence).
    """
    try:
        translator = Translator()
        result = translator.detect(text)
        return f"Detected(lang={result.lang}, confidence={result.confidence})"
    except Exception as e:
        return f"Error: {str(e)}"

def CodeLang(lang: str):
    """
    Повертає код мови за назвою або назву за кодом.
    """
    lang = lang.lower()
    
    # Якщо вхідний параметр є кодом мови в словнику
    if lang in LANGUAGES:
        return LANGUAGES[lang].capitalize()
    
    # Якщо вхідний параметр є назвою мови
    for code, name in LANGUAGES.items():
        if name.lower() == lang:
            return code
            
    return "Language not found"

# --- Основна частина програми ---
if __name__ == "__main__":
    txt = "Доброго дня. Як справи?"
    lang = "en"

    print(f"Оригінал: {txt}")
    
    # 1. Детекція мови
    print(LangDetect(txt))
    
    # 2. Переклад
    print(TransLate(txt, lang))
    
    # 3. Робота з кодами мов
    print(CodeLang("uk"))      # Має вивести Ukrainian
    print(CodeLang("French"))  # Має вивести fr