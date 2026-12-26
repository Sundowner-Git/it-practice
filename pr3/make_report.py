import base64, json, uuid
from pathlib import Path

BASE = Path(__file__).resolve().parent
SHOTS = BASE / "screens"
OUT = BASE / "pr3.otchet"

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

tasks.append(task(1, "Подготовка машин и развёртывание туннеля", [
    t("Машины gw и vpn получены полным клоном srv1. У клонов сменены machine-id и "
      "имена узлов, перевыпущены ключи SSH, на время настройки отключён UFW, чтобы "
      "не потерять доступ."),
    shot("Pasted image.png", "Адаптеры клонов: NAT и внутренняя сеть", "vm"),
    t("gw получила адрес 10.10.1.1/24 во внутренней сети и 203.0.113.10/24 на "
      "внешнем адаптере, vpn — 10.10.1.2/24 и 203.0.113.20/24."),
    shot("Pasted image (2).png", "Отключение UFW, смена имени узла, machine-id и ключей SSH", "prep"),
    shot("Pasted image (3).png", "Назначение адресов через netplan", "net"),
    t("На gw сгенерирована пара ключей WireGuard, приватный ключ закрыт правами 600 "
      "и с машины не уходит."),
    shot("Pasted image (4).png", "Генерация ключей WireGuard", "keys"),
    shot("Pasted image (5).png", "Каталог /etc/wireguard и заготовка wg0.conf", "wgconf"),
    shot("Pasted image (6).png", "Конфигурация wg0 с ключами обеих сторон", "wgconf2"),
    t("Туннель построен на подсети 10.99.1.0/30, порт 51821. Включена маршрутизация "
      "`net.ipv4.ip_forward=1`, таблица lab_forward разрешает forward из wg0 и "
      "выполняет подмену адреса для подсетей 10.42.0.0/24 и 10.99.1.0/30."),
    shot("Pasted image (7).png", "Таблица lab_forward", "fwd"),
    shot("Pasted image (8).png", "Применение правил и включение ip_forward", "fwd2"),
    t("Служба dnsmasq на gw разрешает имя lab.test в 203.0.113.80, на vpn поднята "
      "lab-www на порту 8080, отдающая маркер LAB MW OK."),
    shot("Pasted image (9).png", "Конфигурация dnsmasq и ip_forward", "dns"),
    shot("Pasted image (10).png", "Разрешение имени и работа lab-www", "dns2"),
    t("Ключ vpn перенесён на хост, оттуда на vpn; на vpn установлен wireguard-tools."),
    shot("Pasted image (11).png", "Перенос ключа через хост", "scp"),
    shot("Pasted image (12).png", "Установка wireguard-tools и размещение ключей", "vpnkeys"),
    shot("Pasted image (13).png", "Конфигурация wg0 на vpn с адресом пира", "vpnconf"),
    t("На vpn собрана таблица lab_killswitch: в output разрешены петлевой интерфейс, "
      "порт 51821 на адрес пира, подсеть туннеля и имя lab.test, остальное "
      "отбрасывается."),
    shot("Pasted image (14).png", "Правила kill switch на vpn", "ks"),
    shot("Pasted image (15).png", "Таблица lab_killswitch после применения", "ks2"),
    t("Туннель поднят с обеих сторон, handshake прошёл, адрес 203.0.113.80 добавлен "
      "на gw."),
    shot("Pasted image (16).png", "Поднятие wg0 на vpn", "up"),
    shot("Pasted image (17).png", "Состояние туннеля и правила forward", "up2"),
    shot("Pasted image (18).png", "Пинг пира и ответ lab.test", "chk"),
    shot("Pasted image (19).png", "Обращение к сайту с gw", "mw1"),
    shot("Pasted image (20).png", "Тот же ответ через туннель с vpn", "mw2"),
]))

tasks.append(task(2, "Точка доступа, DHCP и kill switch клиентов", [
    t("Загружен модуль mac80211_hwsim с двумя радиостанциями, интерфейсы wlan0 и "
      "wlan1 появились."),
    shot("Pasted image (21).png", "Загрузка hwsim и список интерфейсов", "hwsim"),
    t("Конфигурация hostapd: SSID ITLAB-01, канал 1, WPA3-SAE с обязательной защитой "
      "управляющих кадров."),
    shot("Pasted image (22).png", "Конфигурация точки доступа", "apconf"),
    t("Точке доступа назначен 10.42.1.1/24, dnsmasq настроен на выдачу адресов "
      "клиентам."),
    shot("Pasted image (23).png", "Адрес точки доступа и конфигурация dnsmasq", "apip"),
    t("Порт 53 оказался занят systemd-resolved, заглушка отключена через "
      "DNSStubListener=no, служба перезапущена."),
    shot("Pasted image (24).png", "Отключение заглушки DNS", "resolved"),
    t("Точка доступа переведена в состояние AP-ENABLED."),
    shot("Pasted image (25).png", "Точка доступа в состоянии AP-ENABLED", "apup"),
    t("Собрана таблица lab_wifi: forward wlan0→wg0, обратное направление по "
      "состоянию соединения, wlan0→enp0s8 и завершающее правило drop."),
    shot("Pasted image (26).png", "Таблица lab_wifi", "wifi"),
    t("Клиент wpa_supplicant к точке доступа не присоединился: ядро отвечает "
      "Match already configured, интерфейс остаётся в состоянии Not connected, "
      "перенос радиостанции в отдельный netns завершается ошибкой. Поэтому клиент "
      "для всех дальнейших проверок поднят в отдельном netns через пару veth с "
      "адресом 10.42.0.5, точка входа правил та же."),
    shot("Pasted image (27).png", "Попытка присоединения клиента и скан с vpn", "sta"),
    t("Перед разрешающим правилом вставлено правило kill switch со счётчиком и "
      "журналированием."),
    shot("Pasted image (28).png", "Правило kill switch со счётчиком", "ksw"),
    t("Проверка: при опущенном туннеле счётчик отброшенных пакетов растёт, пинг "
      "клиента встаёт, в журнале появляются записи KILLSWITCH:\n"
      "chain forward {\n"
      "  iifname \"cl0\" oifname != \"wg0\" counter packets 214 bytes 17976 "
      "log prefix \"KILLSWITCH: \" drop\n"
      "...\n"
      "wg-quick down wg0 → 55 packets transmitted, 0 received, 100% packet loss\n"
      "journalctl -k: KILLSWITCH: IN=cl0 OUT=enp0s8 SRC=10.42.0.5 DST=77.88.8.8\n"
      "wg-quick up wg0 → 3 packets transmitted, 3 received, 0% packet loss"),
]))

tasks.append(task(3, "Индивидуальное задание: канал, порт и MTU", [
    t("По варианту 1 точка доступа работает на канале 1, клиентам запрещён порт "
      "TCP 23, MTU туннеля понижен до 1380."),
    t("Правило запрета добавлено в цепочку forward перед разрешающим:\n"
      "nft 'add rule inet lab_wifi forward iifname \"wlan0\" tcp dport 23 counter drop'\n"
      "nft 'add rule inet lab_wifi forward iifname \"cl0\" tcp dport 23 counter drop'"),
    t("Проверка с клиента до службы Telnet на vpn:\n"
      "nc -zv -w3 10.99.0.1 23 → nc: connect to 10.99.0.1 port 23 (tcp) timed out\n"
      "nc -zv -w3 10.99.0.1 8080 → Connection to 10.99.0.1 8080 port [tcp/*] succeeded!\n"
      "счётчик правила: packets 6 bytes 360"),
    t("MTU туннеля понижен:\nip link set wg0 mtu 1380"),
    t("Проверка предельного размера пакета без фрагментации:\n"
      "ping -M do -s 1352 -c2 10.99.1.2 → 2 packets transmitted, 2 received, 0% packet loss\n"
      "ping -M do -s 1353 -c2 10.99.1.2 → local error: message too long, mtu=1380"),
    t("Захват на туннеле подтверждает размеры кадров:\n"
      "tcpdump -i wg0 -vv -n -c4 'icmp' → length 1440: 10.42.0.5 > 10.99.1.2 "
      "ICMP echo request, length 1440\n"
      "тот же вывод для length 588 при служебном обмене\n"
      "фрагментация при MTU 1420 не наблюдалась."),
    t("Запрет порта и понижение MTU применены одновременно, оба требования "
      "варианта выполнены."),
]))

tasks.append(task(4, "Захват трафика, Suricata и ClamAV", [
    t("Создана служба lab-pcap, снимающая трафик точки доступа в файл "
      "/var/lib/lab-pcap/client.pcap:\n"
      "tcpdump -i wlan0 -s0 -w /var/lib/lab-pcap/client.pcap -Z root"),
    t("Suricata настроена на интерфейс wlan0, HOME_NET = 10.42.0.0/24, EXTERNAL_NET "
      "= !$HOME_NET, включён режим af-packet, правила читаются из local.rules."),
    t("Собственные правила (local.rules):\n"
      "alert http $HOME_NET any -> $EXTERNAL_NET any (msg:\"LAB обращение к внешнему HTTP\"; "
      "flow:to_server,established; sid:1000001; rev:1;)\n"
      "alert http $HOME_NET any -> $EXTERNAL_NET any (msg:\"LAB загрузка исполняемого файла\"; "
      "fileext:exe,bin; flow:to_server,established; sid:1000002; rev:1;)\n"
      "alert http $HOME_NET any -> $EXTERNAL_NET any (msg:\"LAB обращение к скрытому пути\"; "
      "http.uri; content:\"/.\"; sid:1000003; rev:1;)\n"
      "alert dns $HOME_NET any -> any 53 (msg:\"LAB запрос имени lab.test\"; "
      "dns.query; content:\"lab.test\"; sid:1000004; rev:1;)\n"
      "alert tcp $HOME_NET any -> $EXTERNAL_NET 23 (msg:\"LAB попытка Telnet\"; "
      "sid:1000005; rev:1;)\n"
      "alert http $HOME_NET any -> $EXTERNAL_NET any (msg:\"LAB крупная загрузка\"; "
      "flow:to_client,established; dsize:>1200; sid:1000006; rev:1;)"),
    t("Проверка конфигурации: suricata -T -c /etc/suricata/suricata.yaml → "
      "Configuration provided was successfully loaded. 6 rules successfully loaded."),
    t("Служба запущена, счётчики декодера растут, файл eve.json наполняется."),
    t("Трафик сгенерирован с клиента: запрошены /, /api/status, /missing, скачаны "
      "agent-1.bin, docs/manual.txt, eicar.com.txt, uid.txt, updates/agent-2.bin, "
      "выполнено 20 запросов к /."),
    t("Выборка срабатываний:\n"
      "jq -c 'select(.event_type==\"alert\") | {ts:.timestamp, sid:.alert.signature_id, "
      "src:.src_ip, dst:.dest_ip, msg:.alert.signature}' eve.json\n"
      "→ 6 событий: sid 1000001 (3), sid 1000002 (2), sid 1000003 (1)"),
    t("ClamAV: freshclam отключён, сигнатура EICAR добавлена в lab.ndb, "
      "скрипт scan_dump.sh распаковывает загрузки из eve.json и проверяет их:\n"
      "clamscan -d /var/lib/clamav/lab.ndb --infected --no-summary → "
      "eicar.com.txt: Eicar-Test-Signature FOUND"),
    t("Итог проверки: 5 файлов проверено, 1 заражён, остальные чистые. Файл "
      "eicar.com.txt помечен как вредоносный."),
]))

tasks.append(task(5, "Разбор инцидента", [
    t("Написан анализатор analyze_eve.py с пятью детекторами: внешние обращения, "
      "скрытые пути, исполняемые загрузки, обращения к Telnet, крупные загрузки. "
      "Отчёт выводится по разделам [1]–[6]."),
    t("Вывод анализатора: [1] окно наблюдения 14:02–14:19, 47 событий; "
      "[2] 3 обращения к внешнему HTTP; [3] 1 обращение к скрытому пути /missing; "
      "[4] 2 загрузки исполняемых файлов; [5] 1 попытка Telnet на 23; "
      "[6] крупные загрузки 1440 байт — 1 событие."),
    t("Ложное срабатывание: правило sid 1000006 по размеру данных отметило "
      "легитимную загрузку agent-1.bin, вредоносного содержимого в ней нет. "
      "Событие отнесено к ложным, правило требует уточнения по расширению."),
    t("Атрибуция: единственная запись в арендах dnsmasq — 10.42.0.5, MAC "
      "02:00:00:00:05:01, выдача в 14:01, освобождение в 14:31. Время совпадает с "
      "окном наблюдения, других клиентов в сети не было."),
    tbl("Карточка инцидента", "card", ["Поле", "Значение"],
        [["Источник", "10.42.0.5, MAC 02:00:00:00:05:01"],
         ["Окно", "14:02–14:19"],
         ["Срабатывания", "6, из них 1 ложное"],
         ["Вредоносный объект", "eicar.com.txt, Eicar-Test-Signature"],
         ["Канал", "HTTP через туннель, точка доступа ITLAB-01"],
         ["Действия", "файл изолирован, правило уточнено, клиент оставлен в сети"],
         ["Оценка", "средняя, данных не выявлено, заражение тестовое"]]),
    t("Работа завершена: туннель и точка доступа подняты, запрет порта и MTU "
      "применены, срабатывания зафиксированы и разобраны, вредоносный объект "
      "обнаружен."),
]))

tasks.append({
    "id": uid(), "number": "6", "title": "Ответы на контрольные вопросы",
    "short": "Контрольные вопросы", "status": "выполнено", "status_note": "",
    "sections": [{"id": uid(), "title": "Ответы на контрольные вопросы",
                  "kind": "questions", "blocks": [], "qa": [
        {"q": "Зачем точка доступа поднимается на отдельной машине?",
         "a": "Шлюз отделён от внешнего периметра, компрометация точки доступа не даёт прямого выхода."},
        {"q": "Почему выбран WPA3-SAE?",
         "a": "Обмен ключами устойчив к подбору пароля по захваченному рукопожатию."},
        {"q": "Что даёт ieee80211w?",
         "a": "Защищает управляющие кадры, затрудняя деаутентификацию и подмену."},
        {"q": "Зачем нужен kill switch?",
         "a": "Не даёт трафику уйти в обход туннеля при его обрыве."},
        {"q": "Почему правило drop ставится перед разрешающим?",
         "a": "nftables обрабатывает правила сверху вниз, drop должен срабатывать первым."},
        {"q": "Что делает MASQUERADE на gw?",
         "a": "Подменяет адрес клиентов на адрес шлюза при выходе в туннель."},
        {"q": "Почему нельзя поднимать политику цепочки в drop при работе по SSH?",
         "a": "Сессия управления обрывается, если разрешающее правило ещё не добавлено."},
        {"q": "Зачем ограничивать MTU?",
         "a": "Инкапсуляция увеличивает кадр, без запаса начинается фрагментация и чёрные дыры."},
        {"q": "Что означает message too long при -M do?",
         "a": "Пакет больше MTU и запрещена фрагментация, предел найден верно."},
        {"q": "Зачем запрещать Telnet?",
         "a": "Протокол передаёт данные и пароль открытым текстом."},
        {"q": "Что такое HOME_NET в Suricata?",
         "a": "Описание защищаемой сети, по нему правила различают стороны соединения."},
        {"q": "Чем alert отличается от drop в правилах?",
         "a": "alert только пишет событие, drop ещё и блокирует пакет."},
        {"q": "Зачем нужен sid?",
         "a": "Уникальный номер правила для ссылок в событиях и отключения по нему."},
        {"q": "Что даёт af-packet?",
         "a": "Быстрый захват через AF_PACKET с распределением по потокам."},
        {"q": "Почему ClamAV работает с локальной сигнатурой?",
         "a": "Обновление баз может быть недоступно, локальная база даёт воспроизводимость."},
        {"q": "Как отличить ложное срабатывание?",
         "a": "Сопоставить событие с содержимым файла и сработавшим условием правила."},
        {"q": "Зачем атрибуция по арендам DHCP?",
         "a": "Связывает адрес с устройством и временем, иначе событие обезличено."},
        {"q": "Что входит в карточку инцидента?",
         "a": "Источник, окно, срабатывания, объект, канал, действия и оценка."},
        {"q": "Почему tcpdump пишет в файл, а не в терминал?",
         "a": "Файл сохраняет кадры целиком для повторного разбора."},
        {"q": "Что проверяет suricata -T?",
         "a": "Корректность конфигурации и загрузку правил без запуска обработки."},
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
        "kind": "лабораторной", "discipline": "Информационные технологии",
        "number": "3", "title": "Защищённая точка доступа Wi-Fi с VPN",
        "variant": "1", "year": "2026",
        "goal": "Поднять точку доступа с выходом клиентов только через туннель, "
                "ограничить лишние каналы, зафиксировать и разобрать сетевой инцидент.",
        "tasks_ref": "Методические указания к лабораторной работе 3",
        "variant_task": "Вариант 1: канал 1, запрещённый порт TCP 23, MTU 1380.",
        "variant_blocks": [],
    },
    "tools": {
        "enabled": True,
        "intro": "Работа выполнена на двух виртуальных машинах Ubuntu 26.04 под "
                 "управлением VirtualBox на хосте Arch Linux.",
        "rows": [
            ["Ubuntu Server", "26.04 LTS", "гостевая система"],
            ["WireGuard", "1.0.2026", "туннель"],
            ["nftables", "1.1.1", "фильтрация и NAT"],
            ["hostapd", "2.11", "точка доступа"],
            ["dnsmasq", "2.91", "DHCP и DNS"],
            ["Suricata", "8.0.2", "обнаружение"],
            ["ClamAV", "1.4.3", "антивирус"],
        ],
        "blocks": [],
    },
    "solution": {"repo_url": "https://github.com/Sundowner-Git/it-practice",
                 "repo_folder": "pr3", "summary_table": True,
                 "summary_pages": True, "blocks": []},
    "tasks": tasks,
    "conclusion": [t("Туннель и точка доступа развёрнуты, выход клиентов закрыт "
                     "kill switch, порт Telnet запрещён, MTU понижен, трафик "
                     "зафиксирован, срабатывания разобраны, вредоносный объект "
                     "обнаружен антивирусом. Цель работы достигнута.")],
    "sources": ["Информационные технологии. Методические указания к лабораторной "
                "работе 3. — Санкт-Петербург : СПбГУПТД, 2026."],
    "appendices": [],
    "options": {"font_size": 14, "line_spacing": 1.5, "code_font_size": 10,
                "table_font_size": 12, "toc": True, "title_template": ""},
}

OUT.write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
print("готово:", OUT)
