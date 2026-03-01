from googletrans import Translator, LANGUAGES

translator = Translator()


def TransLate(text, lang):
    """
    Перекладає text на мову lang.
    lang можна вводити як код (en) або назву (English).
    """
    try:
        if text is None or text.strip() == "":
            return "Помилка: нема тексту для перекладу."

        if lang is None or lang.strip() == "":
            return "Помилка: не вказана мова."

        lang = lang.strip().lower()

        # якщо введено назву мови - знайдемо її код
        if lang not in LANGUAGES:
            code = None
            for c, name in LANGUAGES.items():
                if name.lower() == lang:
                    code = c
                    break
            if code is None:
                return f"Помилка: мова '{lang}' не знайдена."
        else:
            code = lang

        result = translator.translate(text, dest=code)
        return result.text

    except Exception as e:
        return f"Помилка перекладу: {e}"


def LangDetect(txt):
    """
    Визначає мову тексту та confidence.
    """
    try:
        if txt is None or txt.strip() == "":
            return "Помилка: текст порожній."

        d = translator.detect(txt)
        return f"Detected(lang={d.lang}, confidence={d.confidence})"

    except Exception as e:
        return f"Помилка визначення мови: {e}"


def CodeLang(lang):
    """
    Якщо lang — назва мови (English), повертає код (en).
    Якщо lang — код (en), повертає назву (English).
    """
    if lang is None or lang.strip() == "":
        return "Помилка: мова порожня."

    lang_low = lang.strip().lower()

    # якщо це код
    if lang_low in LANGUAGES:
        return LANGUAGES[lang_low].title()

    # якщо це назва
    for code, name in LANGUAGES.items():
        if name.lower() == lang_low:
            return code

    return f"Помилка: мова '{lang}' не знайдена."


if __name__ == "__main__":
    user_text = input("Введіть текст: ")
    print(LangDetect(user_text))

    user_lang = input("Введіть мову (наприклад English або en): ")

    print("Переклад:", TransLate(user_text, user_lang))
    print("CodeLang:", CodeLang(user_lang))