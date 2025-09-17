import asyncio
from googletrans import Translator, LANGUAGES

translator = Translator()

def CodeLang(lang: str) -> str:
    lang = lang.lower()

    # код → назва
    if lang in LANGUAGES:
        return LANGUAGES[lang]

    # назва → код
    for code, name in LANGUAGES.items():
        if name.lower() == lang:
            return code

    return "Помилка: мова не знайдена."

async def TransLate(text: str, lang: str) -> str:
    code = CodeLang(lang)
    if "Помилка" in code:
        return code
    try:
        result = await translator.translate(text, dest=code)
        return result.text
    except Exception as e:
        return f"Помилка перекладу: {e}"

async def LangDetect(txt: str) -> str:
    try:
        detection = await translator.detect(txt)
        lang_name = CodeLang(detection.lang)
        return f"Мова: {lang_name} ({detection.lang}), впевненість: {detection.confidence:.2f}"
    except Exception as e:
        return f"Помилка визначення мови: {e}"

async def main():
    user_text = input("Введіть текст для перекладу: ")
    target_lang = input("На яку мову перекласти (код або назва): ")

    print("\nРезультати")
    print(await LangDetect(user_text))
    print("Переклад:", await TransLate(user_text, target_lang))

if __name__ == "__main__":
    asyncio.run(main())
