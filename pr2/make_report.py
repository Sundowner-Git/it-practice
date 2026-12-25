import base64, json, uuid
from pathlib import Path

BASE = Path(__file__).resolve().parent
SHOTS = BASE / "screens"
OUT = BASE / "pr2.otchet"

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

tasks.append(task(1, "Подготовка srv1: изоляция от NAT и веб-сервер", [
    t("Первый адаптер srv1 переведён из режима NAT в режим «сеть только для хоста», "
      "чтобы машина перестала выходить в интернет напрямую. На srv1 установлен nginx, "
      "страница отдаёт имя узла и адреса {ref:ufw}."),
    shot("01-ufw-part-a.png", "Правила UFW для 22 и 80 и создание страницы", "ufw"),
    t("Проверка выполнена через curl и браузер: сервер отвечает {ref:curl}, "
      "страница открывается {ref:browser}."),
    shot("02-curl-srv1.png", "Ответ сервера через curl", "curl"),
    shot("03-browser-srv1.png", "Страница srv1 в браузере", "browser"),
]))

tasks.append(task(2, "Снимок состояния srv1", [
    t("Состояние srv1 зафиксировано снимком `part-A`, чтобы к нему можно было "
      "вернуться {ref:snap}."),
    shot("04-snapshot.png", "Создание снимка part-A", "snap"),
]))

tasks.append(task(3, "Клон srv2 и настройка сетевых адаптеров", [
    t("srv1 склонирован в `srv2` в режиме полного клона. Первый адаптер клона оставлен "
      "в сети только для хоста, второй переведён во внутреннюю сеть `itnet1`, "
      "MAC-адрес второго адаптера перегенерирован {ref:clone}."),
    shot("05-clone-nets.png", "Клон и настройка адаптеров", "clone"),
]))

tasks.append(task(4, "Настройка адресации srv2", [
    t("Имя узла изменено на `srv2`, интерфейс внутренней сети получил адрес "
      "`10.10.1.20/24`, DNS заданы явно, маршрут по умолчанию указывает на "
      "`10.10.1.1` {ref:np}."),
    shot("06-srv2-netplan.png", "Конфигурация сети srv2", "np"),
    t("Маршруты и адреса приведены на рисунке {ref:rt}; изначально маршрут по "
      "умолчанию уходил не на тот интерфейс, это исправлено через профиль "
      "NetworkManager."),
    shot("07-srv2-routes.png", "Маршруты srv2", "rt"),
]))

tasks.append(task(5, "Проверка изоляции srv2", [
    t("С srv2 доступен только хост `192.168.56.1`, а внешние адреса не отвечают: "
      "100 % потерь. С самого хоста srv2 во внутренней сети недоступен {ref:iso}."),
    shot("14-isolation-from-host.png", "Недоступность srv2 с хоста", "iso"),
]))

tasks.append(task(6, "Включение маршрутизации на srv1", [
    t("Добавлен третий адаптер NAT как внешний интерфейс `enp0s9` {ref:nic3}, "
      "включён форвардинг пакетов {ref:fwd}."),
    shot("09-srv1-nic3.png", "Внешний интерфейс enp0s9", "nic3"),
    shot("08-forwarding.png", "Включение ip_forward", "fwd"),
    t("Добавлено правило `ufw route allow` из внутренней сети во внешнюю {ref:fwd2}, "
      "в начало before.rules внесён блок `*nat` с MASQUERADE для `10.10.1.0/24` "
      "{ref:nat}."),
    shot("10-ufw-route.png", "Правило маршрутизации UFW", "fwd2"),
    shot("11-masquerade.png", "Правило MASQUERADE", "nat"),
]))

tasks.append(task(7, "Проверка маршрутизации", [
    t("Адрес шлюза на srv1 задан статически {ref:gw}, на srv2 маршрут по умолчанию "
      "переведён на `10.10.1.1` {ref:rt}. Шлюз отвечает, интернет через srv1 "
      "заработал {ref:ok}."),
    shot("12-srv1-netplan.png", "Адрес шлюза на srv1", "gw"),
    shot("13-route-through-srv1.png", "Проверка шлюза и интернета", "ok"),
]))

tasks.append(task(8, "Отключение маршрутизации", [
    t("Маршрут по умолчанию на srv2 снят, интернет пропал {ref:lost}, при этом "
      "доступ к хосту сохранился."),
    shot("15-internet-lost.png", "Потери после снятия маршрута", "lost"),
    t("На srv1 выключен форвардинг, удалено правило маршрутизации {ref:off}."),
    shot("16-routing-off.png", "Отключение форвардинга и правила", "off"),
    t("Правило MASQUERADE удалено из живого набора, файл before.rules возвращён "
      "к исходному виду {ref:natrm}–{ref:clean}."),
    shot("17-masquerade-removed.png", "Удаление MASQUERADE", "natrm"),
    shot("18-before-rules-clean.png", "Файл before.rules без блока nat", "clean"),
]))

tasks.append(task(9, "Соответствие команд Windows и Linux", [
    t("Часть команд методички приведена для Windows; работа выполнялась на Linux, "
      "поэтому использованы эквиваленты. Соответствие сведено в таблицу {ref:map}."),
    tbl("Соответствие команд", "map", ["Задача", "Windows", "Linux"],
        [["Просмотр адресов", "ipconfig /all", "ip -br a"],
         ["Проверка порта", "Test-NetConnection -Port 80", "nc -z хост 80"],
         ["Маршрут по умолчанию", "route -p add", "ip route add default"],
         ["Правило файрвола", "New-NetFirewallRule", "ufw allow / ufw route allow"],
         ["Форвардинг", "свойства адаптера", "sysctl net.ipv4.ip_forward"]]),
]))

tasks.append({
    "id": uid(), "number": "10", "title": "Ответы на контрольные вопросы",
    "short": "Контрольные вопросы", "status": "выполнено", "status_note": "",
    "sections": [{"id": uid(), "title": "Ответы на контрольные вопросы",
                  "kind": "questions", "blocks": [], "qa": [
        {"q": "Чем внутренняя сеть VirtualBox отличается от host-only?",
         "a": "Внутренняя сеть соединяет только гостей между собой и не связана с хостом; "
              "host-only дополнительно связывает гостей с хостом."},
        {"q": "Зачем нужен снимок перед изменениями?",
         "a": "Чтобы вернуть состояние машины целиком, не повторяя настройку."},
        {"q": "Что делает `net.ipv4.ip_forward=1`?",
         "a": "Разрешает ядру пересылать пакеты между интерфейсами, превращая машину "
              "в маршрутизатор."},
        {"q": "Зачем `ufw route allow`?",
         "a": "Разрешает проходящий трафик между зонами; без него форвардинг блокируется."},
        {"q": "Что делает MASQUERADE?",
         "a": "Подменяет адрес источника на адрес внешнего интерфейса, чтобы ответы "
              "вернулись обратно."},
        {"q": "Почему srv2 не имеет доступа в интернет без маршрута на 10.10.1.1?",
         "a": "У неё нет собственного внешнего интерфейса, выход возможен только через "
              "шлюз srv1."},
        {"q": "Почему клиент не видит srv2 по адресу 10.10.1.20?",
         "a": "Этот адрес принадлежит внутренней сети, хост в неё не входит."},
        {"q": "Что произойдёт при удалении правила MASQUERADE?",
         "a": "Пакеты уйдут наружу, но ответы не найдут обратный путь, связь прервётся."},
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
        "number": "2", "title": "Виртуальная сеть в VirtualBox", "variant": "1",
        "year": "2026",
        "goal": "Собрать изолированный стенд из двух машин, настроить маршрутизацию "
                "через промежуточный узел и проверить изоляцию до и после включения "
                "маршрутизации.",
        "tasks_ref": "Методические указания к практической работе 2",
        "variant_task": "Выполнен вариант 1: внутренняя сеть 10.10.1.0/24, имя itnet1.",
        "variant_blocks": [],
    },
    "tools": {
        "enabled": True,
        "intro": "Работа выполнена на персональном компьютере под управлением Arch Linux "
                 "с виртуальными машинами VirtualBox.",
        "rows": [
            ["Arch Linux", "rolling", "операционная система хоста"],
            ["VirtualBox", "7.2.24", "виртуализация"],
            ["Ubuntu Server", "26.04 LTS", "гостевые системы srv1 и srv2"],
            ["nginx", "1.28.3", "веб-сервер"],
            ["UFW", "0.36.2", "межсетевой экран"],
        ],
        "blocks": [],
    },
    "solution": {"repo_url": "https://github.com/Sundowner-Git/it-practice",
                 "repo_folder": "pr2", "summary_table": True,
                 "summary_pages": True, "blocks": []},
    "tasks": tasks,
    "conclusion": [t("Стенд из двух машин собран, изоляция внутренней сети проверена, "
                     "маршрутизация через srv1 с маскарадингом настроена и затем снята. "
                     "Цель работы достигнута.")],
    "sources": ["Информационные технологии. Методические указания к практической "
                "работе 2. — Санкт-Петербург : СПбГУПТД, 2026."],
    "appendices": [],
    "options": {"font_size": 14, "line_spacing": 1.5, "code_font_size": 10,
                "table_font_size": 12, "toc": True, "title_template": ""},
}

OUT.write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
print("готово:", OUT)
