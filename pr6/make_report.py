import base64, json, uuid
from pathlib import Path

BASE = Path(__file__).resolve().parent
SHOTS = BASE / "screens"
OUT = BASE / "pr6.otchet"

def uid(): return uuid.uuid4().hex[:10]
def t(text): return {"id": uid(), "type": "text", "text": text}
def shot(name, caption, label):
    data = base64.b64encode((SHOTS / name).read_bytes()).decode()
    return {"id": uid(), "type": "image", "data": data, "caption": caption,
            "label": label, "width": 15}
def tbl(caption, label, header, rows):
    return {"id": uid(), "type": "table", "caption": caption, "label": label,
            "header": header, "font_size": 0, "rows": rows}
def task(number, title, blocks):
    return {"id": uid(), "number": str(number), "title": title, "short": title,
            "status": "выполнено", "status_note": "",
            "sections": [{"id": uid(), "title": "Ход работы",
                          "kind": "normal", "blocks": blocks}]}

tasks = []

tasks.append(task(1, "Настройка Git и двухфакторная аутентификация", [
    t("Git установлен, версия 2.98.0. В глобальной конфигурации заданы имя и служебный "
      "noreply-адрес GitHub с идентификатором {ref:cfg}, основная ветка по умолчанию — "
      "`main`. Адрес noreply не раскрывает личный почтовый ящик."),
    shot("01-gh-user-id.png", "Идентификатор учётной записи", "uid"),
    shot("02-git-config.png", "Глобальная конфигурация Git", "cfg"),
    t("Двухфакторная аутентификация включена заранее методом приложения-аутентификатора, "
      "дополнительно настроен GitHub Mobile {ref:2fa}."),
    shot("03-2fa-enabled.png", "Включённая двухфакторная аутентификация", "2fa"),
]))

tasks.append(task(2, "Подключение GitHub к среде разработки", [
    t("В WebStorm проверен путь к исполняемому файлу Git и успешно пройден тест "
      "{ref:gitpath}, затем добавлена учётная запись GitHub через браузер {ref:ghacc}."),
    shot("04-webstorm-git-test.png", "Проверка Git в среде разработки", "gitpath"),
    shot("05-webstorm-github.png", "Добавленная учётная запись GitHub", "ghacc"),
]))

tasks.append(task(3, "Публичный репозиторий проекта", [
    t("Создан публичный репозиторий `timp-git-public`, в него отправлен начальный "
      "коммит с файлами проекта {ref:pubcreate}."),
    shot("06-repo-public-create.png", "Создание публичного репозитория и пуш", "pubcreate"),
]))

tasks.append(task(4, "Приватный репозиторий и клонирование", [
    t("Создан приватный репозиторий `timp-git-private`, склонирован, в него добавлен "
      "файл приватной части и выполнен пуш {ref:priv}. Из публичного репозитория файл "
      "приватной части удалён, чтобы наборы не смешивались."),
    shot("07-repo-private-work.png", "Работа с приватным репозиторием", "priv"),
    t("Дополнительно склонирован чужой публичный репозиторий {ref:foreign}."),
    shot("08-clone-foreign.png", "Клонирование чужого репозитория", "foreign"),
]))

tasks.append(task(5, "Основной цикл изменений и откаты", [
    t("Изменены два файла, затем в коммит включён только `index.js` {ref:part}; "
      "стили остались в рабочем дереве. Сообщение коммита исправлено через "
      "`--amend` {ref:amend}."),
    shot("09-partial-commit.png", "Частичный коммит", "part"),
    shot("10-amend.png", "Исправление сообщения коммита", "amend"),
    t("Коммит отправлен {ref:push}, после чего сделана вторая правка с отдельным "
      "коммитом и пушем {ref:push2}. Изменения с удалённой стороны получены через "
      "`fetch` без слияния {ref:fetch}."),
    shot("11-push.png", "Отправка коммита", "push"),
    shot("12-second-change-push.png", "Вторая правка и пуш", "push2"),
    shot("13-fetch.png", "Получение без слияния", "fetch"),
    t("Правка выполнена в веб-интерфейсе {ref:webedit}; локальная и удалённая истории "
      "разошлись {ref:diverge}."),
    shot("14-web-edit.png", "Правка через веб-интерфейс", "webedit"),
    shot("15-pull-diverged.png", "Расхождение историй", "diverge"),
    t("Слияние выполнено с разрешением конфликта {ref:conflict}–{ref:resolve}; в "
      "истории появился merge-коммит {ref:graph}."),
    shot("16-merge-conflict.png", "Конфликт слияния", "conflict"),
    shot("17-conflict-markers.png", "Маркеры конфликта в файле", "markers"),
    shot("18-resolve-commit.png", "Разрешение и коммит", "resolve"),
    shot("19-history-graph.png", "Граф истории", "graph"),
    t("Незакоммиченная правка отменена через `git restore` {ref:restore}. Коммит "
      "откачен через `revert` {ref:revert}, затем откат отменён повторным revert "
      "{ref:revert2}: история сохраняется целиком."),
    shot("20-restore.png", "Отмена незакоммиченной правки", "restore"),
    shot("21-revert.png", "Откат коммита", "revert"),
    shot("22-revert-revert.png", "Отмена отката", "revert2"),
]))

tasks.append(task(6, "Ветка, pull request и защита основной ветки", [
    t("Создана ветка `feature/special-chars` с файлом, в имени которого есть кириллица "
      "и пробел; ветка отправлена и оформлен pull request {ref:pr1}."),
    shot("23-branch-pr.png", "Ветка и созданный pull request", "pr1"),
    t("В PR оставлен ревью-комментарий {ref:review}, после чего PR слит, а ветка "
      "удалена {ref:merged}."),
    shot("24-review-comment.png", "Ревью-комментарий", "review"),
    shot("25-pr-merged-delete.png", "Слияние PR и удаление ветки", "merged"),
    t("Для основной ветки создан активный рулсет `main-protection`: обязательный pull "
      "request и одно одобрение {ref:rs1}–{ref:rs3}. Проверка показала, что прямой пуш "
      "в `main` отклоняется."),
    shot("26-ruleset-create.png", "Создание рулсета", "rs1"),
    shot("27-ruleset-target.png", "Шаблон ветки и требование PR", "rs2"),
    shot("28-ruleset-active.png", "Активный рулсет", "rs3"),
    shot("29-ruleset-approvals.png", "Требование одного одобрения", "rs4"),
]))

tasks.append(task(7, "Разрешение конфликтов", [
    t("В ветке изменена строка README, та же строка изменена в веб-интерфейсе; при "
      "получении возник конфликт {ref:c3}. После правки файла конфликт зафиксирован "
      "коммитом {ref:c4} и оформлен PR {ref:c3}."),
    shot("30-pr2-created.png", "PR с историей конфликта", "c3"),
    shot("31-pr2-merged.png", "Слияние PR", "c4"),
    t("Второй конфликт создан между ветками `conflict/a` и `conflict/b`, изменявшими "
      "одну строку {ref:b1}. Конфликт разрешён вручную, слияние оформлено PR "
      "{ref:b2}."),
    shot("32-conflict-branches.png", "Конфликт между ветками", "b1"),
    shot("33-conflict-markers-branch.png", "Маркеры в файле", "b2"),
    shot("34-resolve-branch-conflict.png", "Разрешённый конфликт", "b3"),
    shot("35-pr3-merged.png", "Слияние PR", "b4"),
    t("Порядок разрешения: открыть файл, убрать маркеры `<<<<<<<`, `=======`, "
      "`>>>>>>>`, оставить требуемое содержимое, затем `git add` и `git commit`."),
]))

tasks.append(task(8, "Игнорирование файлов", [
    t("Создан файл `.env` с секретом и `.gitignore` с правилами `.env` и "
      "`node_modules/` {ref:gi}. Файл конфигурации `config.js` добавлен в репозиторий, "
      "секрет — нет."),
    shot("36-gitignore-pr-merged.png", "Правила .gitignore и слияние PR", "gi"),
    t("Проверка `git check-ignore -v .env` показала сработавшее правило, в `git status` "
      "файл отсутствует {ref:check}."),
    shot("37-check-ignore.png", "Сработавшее правило игнорирования", "check"),
    tbl("Соответствие заданий и рисунков", "map", ["Задание", "Рисунки"],
        [["1", "1–3"], ["2", "4–5"], ["3", "6"], ["4", "7–8"],
         ["5", "9–22"], ["6", "23–29"], ["7", "30–35"], ["8", "36–37"]]),
]))

tasks.append({
    "id": uid(), "number": "9", "title": "Ответы на контрольные вопросы",
    "short": "Контрольные вопросы", "status": "выполнено", "status_note": "",
    "sections": [{"id": uid(), "title": "Ответы на контрольные вопросы",
                  "kind": "questions", "blocks": [], "qa": [
        {"q": "Чем `git fetch` отличается от `git pull`?",
         "a": "fetch только забирает объекты в удалённую ветку, pull сразу сливает "
              "их с текущей."},
        {"q": "Зачем нужен `--amend`?",
         "a": "Чтобы исправить сообщение или состав последнего коммита до отправки."},
        {"q": "Что делает `git revert`?",
         "a": "Создаёт новый коммит, отменяющий изменения указанного, история сохраняется."},
        {"q": "Чем `git restore` отличается от `revert`?",
         "a": "restore откатывает файлы в рабочем дереве, revert создаёт коммит в истории."},
        {"q": "Что означает маркер `=======` в конфликте?",
         "a": "Границу между вариантом из текущей ветки и из сливаемой."},
        {"q": "Зачем `.gitignore`, если файл можно просто не добавлять?",
         "a": "Правило не даёт случайно закоммитить секрет и скрывает шум вроде "
              "`node_modules/`."},
        {"q": "Почему адрес noreply предпочтительнее личной почты?",
         "a": "Он не раскрывает ящик в истории коммитов, но остаётся привязан к аккаунту."},
        {"q": "Что даёт защита основной ветки?",
         "a": "Изменения попадают в неё только через проверенный pull request, "
              "случайный прямой пуш отклоняется."},
    ]}]})

rep = {
    "format": 1,
    "profile": {
        "student_name": "Сарпов Н. И.", "group": "МД-7", "course": "1",
        "teacher_position": "Старший преподаватель", "teacher_name": "Тян А. В.",
        "institute": "Институт информационных технологий и автоматизации",
        "department": "Интеллектуальных систем и защиты информации",
        "specialty": "10.03.01 Информационная безопасность",
        "city": "Санкт-Петербург",
    },
    "work": {
        "kind": "практической", "discipline": "Информационные технологии",
        "number": "6", "title": "Работа с Git и GitHub", "variant": "1", "year": "2026",
        "goal": "Освоить базовый цикл работы с системой контроля версий Git и "
                "удалённым репозиторием GitHub: ветки, pull request, разрешение "
                "конфликтов, откаты и игнорирование файлов.",
        "tasks_ref": "Методические указания к практической работе 6",
        "variant_task": "Выполнен вариант 1.", "variant_blocks": [],
    },
    "tools": {
        "enabled": True,
        "intro": "Работа выполнена на персональном компьютере под управлением Arch Linux.",
        "rows": [
            ["Arch Linux", "rolling", "операционная система"],
            ["Git", "2.98.0", "контроль версий"],
            ["GitHub CLI", "2.108.0", "работа с GitHub"],
            ["WebStorm", "2026.3.2", "среда разработки"],
        ],
        "blocks": [],
    },
    "solution": {"repo_url": "https://github.com/Sundowner-Git/timp-git-public",
                 "repo_folder": "it/pr6", "summary_table": True,
                 "summary_pages": True, "blocks": []},
    "tasks": tasks,
    "conclusion": [t("Освоен полный цикл работы с Git и GitHub: настройка, публичный и "
                     "приватный репозитории, частичные коммиты, ветки, pull request, "
                     "ревью, защита основной ветки, разрешение конфликтов и "
                     "игнорирование файлов. Цель работы достигнута.")],
    "sources": ["Информационные технологии. Методические указания к практической "
                "работе 6. — Санкт-Петербург : СПбГУПТД, 2026."],
    "appendices": [],
    "options": {"font_size": 14, "line_spacing": 1.5, "code_font_size": 10,
                "table_font_size": 12, "toc": True, "title_template": ""},
}

OUT.write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
print("готово:", OUT)
