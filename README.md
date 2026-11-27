# Методичка 12-го потока IT-ПАРКа

Семь учебных глав по первым занятиям 12-го потока. Внутри теория, частые ошибки, 21 разбор, самостоятельная работа и вопросы для самопроверки. Отдельные страницы содержат карту исходников, практикум, формат занятий и план курса.

[Сайт методички](https://itpark32.github.io/school-12-metodichka/)

## Локальный запуск

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-docs.txt
mkdocs serve
```

В Windows активируйте `.venv\Scripts\activate`. После запуска откройте [локальный сайт](http://127.0.0.1:8000/).

## Проверки

```bash
python scripts/update_reading_times.py
python scripts/check_content.py
python -m unittest discover -s tests -v
mkdocs build --strict
```

После правок пересчитывайте время чтения. Оценка чтения учитывает текст и видимые блоки кода. Диапазон практики задан отдельно по объёму заданий. Тесты запускают примеры Python из Markdown на обычных и граничных входах. Им достаточно стандартной библиотеки.

## Публикация

Workflow `deploy-pages` проверяет методичку и публикует результат строгой сборки при пуше в `main`. Ручной запуск доступен через Actions. Для первого развёртывания в настройках репозитория **Pages → Build and deployment → Source** выберите **GitHub Actions**. Выходная папка `site/` генерируется при сборке.

## Источники

Содержание сверено с семью тематическими PDF, планом курса и матрицей компетенций из соседнего каталога `school-12-metodichka-infgraph/PDF`. Ссылки на 11 учебных скриптов привязаны к [версии исходников от 22 ноября 2026 года](https://github.com/amsmyslov2808/school_12/tree/628fe09019fabefddb657197ddbd54ea2897caad/school_12_python_projects).

Структура уроков, стили и сборка MkDocs Material основаны на методичках [10-го](https://github.com/itpark32/school-10-metodichka) и [11-го](https://github.com/itpark32/school-11-metodichka) потоков.
