from googletrans import Translator, LANGUAGES

translator = Translator()

def CodeLang(lang: str) -> str:
    lang = lang.lower()
    if lang in LANGUAGES:
        return LANGUAGES[lang]
    for code, name in LANGUAGES.items():
        if name.lower() == lang:
            return code
    return "Помилка: мова не знайдена."


def TransLate(text: str, lang: str) -> str:
    code = CodeLang(lang)
    if "Помилка" in code:
        return code
    try:
        result = translator.translate(text, dest=code)
        return result.text
    except Exception as e:
        return f"Помилка перекладу: {e}"


def LangDetect(txt: str) -> str:
    try:
        detection = translator.detect(txt)
        lang_name = CodeLang(detection.lang)
        return f"Мова: {lang_name} ({detection.lang}), впевненість: {detection.confidence:.2f}"
    except Exception as e:
        return f"Помилка визначення мови: {e}"


if __name__ == "__main__":
    user_text = input("Введіть текст для перекладу: ")
    target_lang = input("На яку мову перекласти (код або назва): ")

    print("\nРезультати")
    print(LangDetect(user_text))
    print("Переклад:", TransLate(user_text, target_lang))
