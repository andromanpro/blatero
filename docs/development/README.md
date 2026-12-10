# Карта исходников Blatero

[Обзор проекта](../../README.md) · [Пользовательская справка](../wiki/User-Guide.md) · [Версии](../../CHANGELOG.md)

Код приложения расположен в [`src/blatero/`](../../src/blatero) и импортируется
как пакет `blatero`. Для запуска команды из checkout используйте
`python blatero_cli.py КОМАНДА [АРГУМЕНТЫ]`. `--help` показывает список команд.
Прежние команды запуска и пути, записанные в ярлыках и хуках, обслуживают
короткие файлы совместимости в корне.

## Правило состава репозитория

- Код приложения и фоновых процессов добавляйте в `src/blatero/`, тесты в
  `tests/`, сборку и проверки в `ci/`, документацию в `docs/`, ресурсы интерфейса
  в `assets/` и `templates/`.
- В корне храните только файлы из перечня `ci/check_layout.py`. Python-файлы
  совместимости вызывают `blatero_cli.run()` для своей команды. Новый код
  команды добавляйте в пакет и вызывайте через существующий `blatero_cli.py`.
- Черновики, локальные данные, логи, промежуточные сборки и отчёты прогонов
  храните вне Git. Начните проверку перед коммитом с
  `python ci/check_layout.py`. Она проверяет состав индекса. Тот же контроль
  выполняется на GitHub и перед сборкой пакетов.

Проверки из checkout запускаются командами `python -m pip install -r
ci/requirements-dev.txt` и `python -m pytest` в окружении Python 3.12.

## Звук и распознавание

| Файл | Назначение |
|---|---|
| [audio_capture.py](../../src/blatero/audio_capture.py) | Независимый захват аудио и передача PCM получателям |
| [live.py](../../src/blatero/live.py) | Координация микрофона, системного звука, записи и распознавания |
| [local_whisper.py](../../src/blatero/local_whisper.py) | Локальное распознавание Whisper |
| [speechkit_stream.py](../../src/blatero/speechkit_stream.py) | Потоковое распознавание Yandex SpeechKit |
| [transcript_events.py](../../src/blatero/transcript_events.py) | Первичный журнал реплик и читаемый транскрипт |

[Формат транскрипта](TRANSCRIPT_FORMAT.md) · [Модели разделения говорящих](DIARIZATION_MODELS.md)

## Подсказки, материалы и отчёт

| Файл | Назначение |
|---|---|
| [copilot.py](../../src/blatero/copilot.py) | Подсказки по разговору и подключённым материалам |
| [llm.py](../../src/blatero/llm.py) | Поставщики ИИ и общий выход к моделям |
| [workspace_context.py](../../src/blatero/workspace_context.py) | Подготовка контекста рабочей папки |
| [meeting_capture.py](../../src/blatero/meeting_capture.py) | Подключение контекста к начатой записи |
| [report.py](../../src/blatero/report.py) | Формирование отчёта |
| [report_review.py](../../src/blatero/report_review.py) | Проверка выводов перед сохранением результата |

## Проекты и знания

| Файл | Назначение |
|---|---|
| [project_store.py](../../src/blatero/project_store.py) | Карточки задач, статусы, основания и история |
| [project_api.py](../../src/blatero/project_api.py) | Локальный HTTP API проектов, задач и библиотеки, Bearer-ключи агентов |
| [knowledge_hub.py](../../src/blatero/knowledge_hub.py) | Хранение и поиск знаний |
| [knowledge_cli.py](../../src/blatero/knowledge_cli.py) | CLI поиска, чтения источников и предложений в базу знаний |
| [knowledge_worker.py](../../src/blatero/knowledge_worker.py) | Фоновый сбор и актуализация источников |
| [meeting_memory.py](../../src/blatero/meeting_memory.py) | Память договорённостей по проектам |
| [project_session_catalog.py](../../src/blatero/project_session_catalog.py) | Локальный импорт истории сессий агентов |

У импортёра истории рабочий каталог задаётся параметром `--workspace`.
По умолчанию используется родительская папка исходников приложения.

## Приватность и качество распознавания

| Файл | Назначение |
|---|---|
| [privacy.py](../../src/blatero/privacy.py) | Базовая очистка текста перед обращением к модели |
| [privacy_inspector.py](../../src/blatero/privacy_inspector.py) | Локальное распознавание имён, организаций и мест через Natasha |
| [workspace_privacy.py](../../src/blatero/workspace_privacy.py) | Просмотр и подтверждение отправки материалов рабочей папки |
| [quality_benchmark.py](../../src/blatero/quality_benchmark.py) | Ручная разметка эталона качества по архивным записям |
| [transcript_eval.py](../../src/blatero/transcript_eval.py) | Расчёт метрик транскрипта |
| [speaker_diarization.py](../../src/blatero/speaker_diarization.py) | Послевстречное разделение голосов и назначение имён |
| [speaker_profiles.py](../../src/blatero/speaker_profiles.py) | Локальный банк голосов и предложения имён |

[Аудио, говорящие и эталон качества](../wiki/Audio-and-Speakers.md) ·
[Приватность и провайдеры](../wiki/Privacy-and-Providers.md) ·
[Подключение агентов и работа с задачами](../wiki/Projects.md)

## Интерфейс и сборка

- [panel.py](../../src/blatero/panel.py) запускает FastAPI, WebSocket и веб-панель.
- [assets](../../assets) содержит интерфейс, стили и локальные ресурсы.
- [templates](../../templates) содержит HTML-шаблоны.
- [ci/build_release.py](../../ci/build_release.py) собирает подписанный пакет исходников приложения.
- [ci/build_windows_portable.py](../../ci/build_windows_portable.py) собирает Windows portable.
- [ci/check_public_content.py](../../ci/check_public_content.py) проверяет выбранные для публикации файлы.

Проверка публичного состава запускается из корня репозитория.

```text
python ci/check_public_content.py
```

Ключи поставщиков, данные встреч и рабочие базы создаются в каталоге данных
пользователя. Расположение программы и данных определяет
[app_paths.py](../../src/blatero/app_paths.py). Настройка описана в
[руководстве по установке](../wiki/Installation-Recovery-Updates.md).
