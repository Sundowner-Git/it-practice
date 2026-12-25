import base64, json, uuid
from pathlib import Path

BASE = Path(__file__).resolve().parent
SHOTS = BASE / "screens"
OUT = BASE / "pr1.otchet"

def uid():
    return uuid.uuid4().hex[:10]

def t(text):
    return {"id": uid(), "type": "text", "text": text}

def shot(name, caption, label):
    data = base64.b64encode((SHOTS / name).read_bytes()).decode()
    return {"id": uid(), "type": "image", "data": data,
            "caption": caption, "label": label, "width": 15}

def tbl(caption, label, header, rows):
    return {"id": uid(), "type": "table", "caption": caption, "label": label,
            "header": header, "font_size": 0, "rows": rows}

def task(number, title, blocks):
    return {"id": uid(), "number": str(number), "title": title, "short": title,
            "status": "выполнено", "status_note": "",
            "sections": [{"id": uid(), "title": "Ход работы",
                          "kind": "normal", "blocks": blocks}]}

tasks = []

tasks.append(task(1, "Создание виртуальной машины и установка Ubuntu", [
    t("Виртуальная машина `srv1` создана в VirtualBox: 4 ГБ ОЗУ, 20 ГБ диск VDI, "
      "два vCPU, контроллер LSI Logic, шина SATA, первый адаптер — NAT. "
      "Параметры приведены на рисунках {ref:vm1}–{ref:vm2}."),
    shot("01a-vm-general.png", "Параметры виртуальной машины", "vm1"),
    shot("01b-vm-storage-nat.png", "Диск VDI на SATA и адаптер NAT", "vm2"),
    t("Установлена Ubuntu Server, имя узла `srv1`, учётная запись `student`, "
      "включён `openssh-server`, сон и автовход отключены. Версия системы и имя узла "
      "показаны на рисунке {ref:os}."),
    shot("01c-os-hostname.png", "Версия системы и имя узла srv1", "os"),
]))

tasks.append(task(2, "Настройка статической адресации", [
    t("Второй адаптер переведён в режим «сеть только для хоста» с подсетью "
      "`192.168.56.0/24`. Интерфейс `enp0s8` получил адрес `192.168.56.10/24`, "
      "шлюз `192.168.56.1`, DNS-серверы `8.8.8.8` и `1.1.1.1`."),
    shot("00-ip-link-before.png", "Интерфейсы до настройки: только NAT", "link"),
    shot("01-hostname-adapter.png", "Появившийся адаптер enp0s8", "adapter"),
    t("Параметры заданы в конфигурации netplan и применены; маршрут по умолчанию "
      "через host-only шлюз получил метрику 200, чтобы NAT остался основным. "
      "Проверка адреса, маршрутов и связи со шлюзом — на рисунке {ref:net}."),
    shot("02-ip-route-ping.png", "Адрес, маршруты и ping шлюза", "net"),
]))

tasks.append(task(3, "Включение межсетевого экрана UFW", [
    t("Изучена справка `man ufw` {ref:man}. Межсетевой экран включён, входящие "
      "соединения по умолчанию запрещены, журналирование установлено на уровень low."),
    shot("03-man-ufw.png", "Справка man ufw", "man"),
    shot("04-ufw-enable-status.png", "Включение UFW и статус", "enable"),
]))

tasks.append(task(4, "Разрешение SSH с хоста", [
    t("Добавлено единственное правило: порт 22 доступен только с адреса "
      "`192.168.56.1`. Вход по host-only адресу выполнен успешно {ref:ssh}."),
    shot("05-allow-ssh-and-login.png", "Правило для порта 22 и вход по SSH", "ssh"),
]))

tasks.append(task(5, "Установка средств диагностики", [
    t("Установлены `squid`, `tcpdump`, `curl`, `netcat-openbsd`, `python3` и `screen`; "
      "версии приведены на рисунке {ref:ver}."),
    shot("06-packages.png", "Установка пакетов", "pkgs"),
    shot("07-versions.png", "Версии установленных утилит", "ver"),
]))

tasks.append(task(6, "Запуск тестового HTTP-сервера", [
    t("Тестовый сервер поднят на порту 8080 в фоне, порт слушается, "
      "с хоста получен ответ 200 с листингом каталога {ref:srv}–{ref:c200}."),
    shot("08-server-run.png", "Запущенный HTTP-сервер", "srv"),
    shot("09-ss-listen.png", "Слушающий порт 8080", "ss"),
    shot("10-curl-200.png", "Ответ 200 с хоста", "c200"),
]))

tasks.append(task(7, "Блокировка и восстановление доступа к HTTP", [
    t("Порт 8080 заблокирован правилом `deny`; с хоста соединение перестало "
      "устанавливаться и завершилось таймаутом {ref:deny}–{ref:to}."),
    shot("11-deny-8080.png", "Правило запрета для 8080", "deny"),
    shot("12-curl-timeout.png", "Таймаут соединения после запрета", "to"),
    t("После удаления запрета доступ восстановлен, `curl` снова вернул 200 {ref:rest}."),
    shot("13-curl-restored.png", "Доступ восстановлен", "rest"),
]))

tasks.append(task(8, "Блокировка ICMP", [
    t("Правило `deny proto icmp` в этой версии UFW не поддерживается, поэтому "
      "строка `-A ufw-before-input -p icmp --icmp-type echo-request -j ACCEPT` "
      "в `/etc/ufw/before.rules` закомментирована, файл перезагружен {ref:rules}. "
      "Хост перестал получать ответы: 100 % потерь {ref:rules}."),
    shot("14-before-rules-ping-blocked.png", "Закомментированное правило и потери пакетов", "rules"),
    t("После возврата файла из резервной копии ping снова проходит {ref:prest}."),
    shot("15-ping-restored.png", "Ответы на ping восстановлены", "prest"),
]))

tasks.append(task(9, "Журналирование работы экрана", [
    t("В журнале ядра присутствуют записи `UFW BLOCK` для порта 8080 и для "
      "ICMP-запросов типа 8 {ref:log}. Таблица соответствия пунктов и рисунков "
      "приведена ниже."),
    shot("16-ufw-log.png", "Записи UFW BLOCK в журнале", "log"),
    tbl("Соответствие пунктов методички и рисунков", "map",
        ["Пункт", "Рисунок"],
        [["1.1–1.2", "1–4"], ["1.3", "5–7"], ["1.4", "8–9"],
         ["1.5", "10"], ["2", "11–12"], ["3", "13–15"],
         ["4", "16–17"], ["5", "18–19"], ["6", "20"]]),
]))

tasks.append({
    "id": uid(), "number": "10",
    "title": "Ответы на контрольные вопросы",
    "short": "Контрольные вопросы",
    "status": "выполнено", "status_note": "",
    "sections": [{"id": uid(), "title": "Ответы на контрольные вопросы",
                  "kind": "questions", "blocks": [],
                  "qa": [
        {"q": "Чем host-only сеть отличается от NAT?",
         "a": "Host-only связывает гостя только с хостом и другими гостями этой сети, "
              "без выхода в интернет; NAT даёт выход наружу через адрес хоста."},
        {"q": "Почему SSH разрешён только с адреса 192.168.56.1?",
         "a": "Чтобы порт администрирования был открыт лишь для доверенного хоста, "
              "а не для всей сети."},
        {"q": "Что делает правило ufw deny 8080/tcp?",
         "a": "Запрещает входящие соединения на порт 8080, пакеты отбрасываются, "
              "клиент получает таймаут."},
        {"q": "Зачем нужен журнал UFW?",
         "a": "Он фиксирует заблокированные пакеты с адресами и портами, "
              "что позволяет разбирать инциденты."},
        {"q": "Почему блокировка ICMP сделана через before.rules?",
         "a": "Разбор протокола ICMP в правилах ufw не поддерживается, а before.rules "
              "применяется до пользовательских правил и управляет эхо-запросами."},
        {"q": "Что произойдёт при потере правила для порта 22?",
         "a": "Текущая сессия сохранится, но новые подключения будут отброшены — "
              "доступ к серверу пропадёт."},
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
        "kind": "практической",
        "discipline": "Информационные технологии",
        "number": "1",
        "title": "Настройка сети Ubuntu, SSH и межсетевой экран UFW",
        "variant": "1",
        "year": "2026",
        "goal": "Настроить сетевые интерфейсы виртуальной машины, обеспечить удалённый "
                "доступ по SSH и освоить управление правилами межсетевого экрана UFW.",
        "tasks_ref": "Методические указания к лабораторной работе 1",
        "variant_task": "Выполнен вариант 1: подсеть 192.168.56.0/24, адрес srv1 192.168.56.10.",
        "variant_blocks": [],
    },
    "tools": {
        "enabled": True,
        "intro": "Работа выполнена на персональном компьютере под управлением Arch Linux "
                 "с виртуальной машиной VirtualBox.",
        "rows": [
            ["Arch Linux", "rolling", "операционная система хоста"],
            ["VirtualBox", "7.2.24", "виртуализация"],
            ["Ubuntu Server", "26.04 LTS", "гостевая система srv1"],
            ["OpenSSH", "10.2", "удалённый доступ"],
            ["UFW", "0.36", "межсетевой экран"],
            ["curl, tcpdump, nc", "8.18.0, 4.99.6, 1.234", "диагностика"],
        ],
        "blocks": [],
    },
    "solution": {"repo_url": "https://github.com/Sundowner-Git/tmp-practice",
                 "repo_folder": "it/pr1", "summary_table": True,
                 "summary_pages": True, "blocks": []},
    "tasks": tasks,
    "conclusion": [t("Настроены сетевые интерфейсы виртуальной машины, организован "
                     "удалённый доступ по SSH и освоено управление правилами UFW: "
                     "разрешение и запрет портов, блокировка ICMP, журналирование. "
                     "Цель работы достигнута.")],
    "sources": [
        "Информационные технологии. Методические указания к лабораторной работе 1. — "
        "Санкт-Петербург : СПбГУПТД, 2026.",
    ],
    "appendices": [],
    "options": {"font_size": 14, "line_spacing": 1.5, "code_font_size": 10,
                "table_font_size": 12, "toc": True, "title_template": ""},
}

OUT.write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
print("готово:", OUT)
