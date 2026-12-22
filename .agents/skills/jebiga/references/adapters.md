# Как создать и подключить свой адаптер

Адаптер передаёт задание исполнителю и возвращает результат в JEBIGA. Для переноса адаптера достаточно одного файла Python. Пользователь может установить его в свой проект без изменения Core.

Если у вас уже есть файл с константами `ADAPTER` и `VERSION`, перейдите к [установке](#установка). Для разового подключения другого файла используйте `runtime add ИМЯ --adapter ./файл.py --model МОДЕЛЬ`. При разовом подключении JEBIGA не добавляет имя адаптера в каталог проекта.

## Создание

Выполняйте команды из корня проекта с JEBIGA Core 0.12.0 или новее. Для примера используйте новый проект. Понадобится Python 3.11 или новее.

```sh
jebiga=.agents/skills/jebiga/scripts/jebiga.py
python3 "$jebiga" runtime init counter
```

Откройте файл `counter.py`. Команда создаёт его по [шаблону](../assets/adapter.py.tmpl) и сохраняет существующие файлы. В примере исполнитель считает слова в тексте. Ему не нужны сеть, модель ИИ и ключ.

- `ADAPTER` задаёт уникальное имя в каталоге проекта. Начните его со строчной латинской буквы. Далее используйте строчные латинские буквы, цифры и знак `_`.
- `VERSION` задаёт версию вида `0.1.0`. Обе константы задайте строками на уровне модуля. JEBIGA читает их без импорта.
- `describe(model)` сообщает возможности исполнителя. Поле `engine` обозначает версию среды. В `tools` перечислите доступные инструменты. Если модель недоступна, верните `available=False`.
- `run(request)` выполняет одно задание. Поле `instructions` содержит инструкции роли, а `context` содержит задание и разрешённые данные.
- `main()` читает запрос из стандартного ввода и печатает один ответ JSON. Сохраните [формат протокола](runtime.md#как-написать-свой-адаптер). При ошибке завершите процесс с ненулевым кодом.

## Установка

Проверьте код и источник файла. При создании профиля JEBIGA запустит этот код с вашими правами. Временный каталог не ограничивает доступ к файлам и сети.

```sh
jebiga=.agents/skills/jebiga/scripts/jebiga.py
python3 "$jebiga" runtime install counter.py
python3 "$jebiga" runtime discover --provider counter
```

Проверьте поля `origin` и `adapter`. Значения `project` и `ready` означают, что JEBIGA нашёл установленную копию. Установка и поиск не запускают код адаптера. Для другого проекта повторите установку из того же файла.

## Подключение модели

Создайте профиль `local_counter`. В примере `demo` обозначает локальный счётчик. Для одной установки можно создать несколько профилей с разными моделями.

```sh
python3 "$jebiga" runtime add local_counter --adapter counter --model demo
python3 "$jebiga" runtime check local_counter
```

Проверьте поле `available`. Для этого примера ожидается `true`. Для внешней модели локальная проверка не подтверждает доступ у поставщика.

## Пробное задание

Пример рассчитан на пустой учебный проект без обязательного допуска. В рабочем проекте соблюдайте правила команды и [порядок выдачи задания](runtime.md#как-выполнить-задание). Для первой задачи JEBIGA выдаст номер `JEBIGA-001`.

```sh
cat > .jebiga/extensions/jebiga_reader.agent <<'TOML'
name = "jebiga_reader"
description = "Проверка объёма текста."
developer_instructions = "Сообщите количество слов в тексте."
TOML
python3 "$jebiga" new --no-team
python3 "$jebiga" add JEBIGA-001 jebiga_reader
echo 'Один два три' | python3 "$jebiga" run JEBIGA-001 jebiga_reader --runtime local_counter
```

В поле `result` ожидается «Количество слов — 3.». Поле `usage.words` содержит число `3`. JEBIGA сохраняет отчёт в `.jebiga/tasks/JEBIGA-001/runs/`. В чате можно попросить «JEBIGA, поручите читателю подсчёт слов через профиль local_counter».

## Подключение своего API

Создайте второй файл командой `python3 "$jebiga" runtime init atlas`. Следующий пример описывает условный сервис. Сервис принимает инструкции и текст, возвращает модель, признак завершения и результат. Адрес `api.example.invalid` служит примером. Перед подключением укажите проверенный адрес своего сервиса. Сверьте формат запроса и ответа с его документацией.

В файле `atlas.py` замените функции `describe` и `run` следующим кодом. Сохраните константы, импорты и функцию `main`.

```python
def describe(model):
    return dict(api=1, adapter=ADAPTER, version=VERSION, model=model,
                available=model == "text-v1", engine="atlas-api-1",
                delivery="external", tools=[])


def run(request):
    from http.client import HTTPSConnection
    import os

    key = os.environ.pop("JEBIGA_API_KEY")
    payload = dict(model=request["model"], instructions=request["instructions"],
                   text=request["context"])
    client = HTTPSConnection("api.example.invalid", timeout=60)
    try:
        client.request("POST", "/v1/tasks", body=json.dumps(payload).encode(),
                       headers={"Content-Type": "application/json",
                                "Authorization": "Bearer " + key})
        response = client.getresponse()
        if response.status != 200:
            sys.exit(1)
        data = json.load(response)
    finally:
        client.close()
    if data["model"] != request["model"] or data["completed"] is not True:
        sys.exit(1)
    return dict(api=1, id=request["id"], model=data["model"],
                result=data["text"], usage=data.get("usage", {}))
```

При передаче данных за пределы машины укажите `delivery="external"`. Получайте ключ только в `run`. Не помещайте его в исходный файл, параметры запуска, сообщения или журналы. Не пересылайте ключ при перенаправлении запроса.

```sh
python3 "$jebiga" runtime install atlas.py --api-key
python3 "$jebiga" runtime discover --provider atlas
python3 "$jebiga" runtime add atlas_reader --adapter atlas --model text-v1 --allow-external
python3 "$jebiga" runtime check atlas_reader
```

- `--api-key` разрешает этому адаптеру получать отдельный ключ. По умолчанию задайте переменную `JEBIGA_ATLAS_API_KEY` в среде запуска JEBIGA. Для другого имени замените `ATLAS` именем адаптера в верхнем регистре.
- На macOS можно создать запись `JEBIGA.atlas` в Связке ключей. Для учётной записи `work` добавьте `--credential keychain:work` к команде `runtime add`.
- `--allow-external` разрешает передачу данных внешнему исполнителю. Добавляйте параметр только при наличии разрешения. Для внешнего сервиса без ключа пропустите `--api-key`.
- `runtime check` проверяет доступ к ключу. При `run` процесс адаптера получает его через переменную `JEBIGA_API_KEY`. Сначала проверьте новый сервис на разрешённых тестовых данных. Поставщик может взимать плату.

## Обновление и удаление

Измените исходный файл и увеличьте `VERSION`. Повторите установку с параметром `--replace`. Если адаптеру нужен ключ, снова укажите `--api-key`.

```sh
python3 "$jebiga" runtime install counter.py --replace
python3 "$jebiga" runtime add local_counter --adapter counter --model demo --replace
python3 "$jebiga" runtime check local_counter
```

JEBIGA хранит копию адаптера в `.jebiga/extensions/counter.adapter` и профиль в `.jebiga/runtimes/local_counter.json`. Изменение исходного файла не меняет эти копии. После замены кода или разрешения на ключ прежние профили по имени блокируются. Обновите каждый профиль отдельно. При обязательном допуске повторите испытание изменённой конфигурации.

Чтобы убрать установленную копию, выполните `python3 "$jebiga" runtime uninstall counter`. Исходный файл, профили и отчёты сохранятся. Для возобновления работы установите прежнюю копию или обновите профили.

## Если подключение не работает

- При конфликте имён измените `ADAPTER`. Имена из каталога Core заняты.
- Если `runtime discover` указывает `invalid_adapters`, проверьте установленную копию. Восстановите её из проверенного файла через `runtime install` с `--replace`.
- Если JEBIGA сообщает о несовпадении версии, сверьте `ADAPTER` и `VERSION` с ответом `describe`. Проверьте точное имя модели.
- Если `runtime list` показывает `blocked`, проверьте установленную версию, ссылку на ключ и результат `runtime check`. Для профиля из `invalid_profiles` восстановите исходный адаптер или пересоздайте профиль.
