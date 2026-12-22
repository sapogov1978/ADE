"""Выбор языка первого вопроса до ответа заказчика."""

import os
import re


# В чате нужен только вопрос. В терминале добавляем подсказку о формате ответа.
PROMPTS = {
    "ar": ("ما اللغة التي تود العمل بها؟", "أدخل رمز اللغة"),
    "cs": ("V jakém jazyce chcete pracovat?", "Zadejte kód jazyka"),
    "de": ("In welcher Sprache möchten Sie arbeiten?", "Geben Sie den Sprachcode ein"),
    "en": ("What language would you like to work in?", "Enter a language code"),
    "es": ("¿En qué idioma quiere trabajar?", "Indique el código del idioma"),
    "fr": ("Dans quelle langue souhaitez-vous travailler ?", "Saisissez le code de la langue"),
    "hi": ("आप किस भाषा में काम करना चाहेंगे?", "भाषा का कोड दर्ज करें"),
    "hr": ("Na kojem jeziku želite raditi?", "Unesite oznaku jezika"),
    "it": ("In quale lingua vuole lavorare?", "Inserisca il codice della lingua"),
    "ja": ("どの言語で作業しますか？", "言語コードを入力してください"),
    "ko": ("어떤 언어로 작업하시겠어요?", "언어 코드를 입력하세요"),
    "nl": ("In welke taal wilt u werken?", "Voer de taalcode in"),
    "pl": ("W jakim języku chcesz pracować?", "Podaj kod języka"),
    "pt": ("Em que idioma deseja trabalhar?", "Indique o código do idioma"),
    "ru": ("На каком языке будем работать?", "Укажите код языка"),
    "sr": ("На ком језику желите да радимо?", "Унесите ознаку језика"),
    "sr-latn": ("Na kom jeziku želite da radimo?", "Unesite oznaku jezika"),
    "tr": ("Hangi dilde çalışmak istersiniz?", "Dil kodunu girin"),
    "uk": ("Якою мовою будемо працювати?", "Укажіть код мови"),
    "zh": ("您希望使用哪种语言工作？", "请输入语言代码"),
    "zh-hant": ("您希望使用哪種語言工作？", "請輸入語言代碼"),
}


def locale_candidates():
    for key in ("LC_ALL", "LC_MESSAGES", "LANGUAGE", "LANG"):
        value = os.environ.get(key, "").strip()
        if value:
            return value.split(":") if key == "LANGUAGE" else [value]
    return []


def first_prompt():
    """Настройки среды выбирают только текст вопроса. Не сохраняйте их как ответ."""
    for item in locale_candidates():
        if item.lower().partition(".")[0] in ("c", "posix"):
            break
        match = re.fullmatch(
            r"([a-z]{2,3})(?:[-_]([a-z]{4}))?(?:[-_]([a-z]{2}|[0-9]{3}))?"
            r"(?:\.[\w-]+)?(?:@([\w-]+))?", item.lower(), re.ASCII)
        if not match:
            continue
        base, script, region, modifier = match.groups()
        if not script:
            if base == "sr" and modifier == "latin":
                script = "latn"
            if base == "zh" and region in ("tw", "hk", "mo"):
                script = "hant"
        if base in PROMPTS:
            return PROMPTS.get(f"{base}-{script}", PROMPTS[base])
    return PROMPTS["en"]
