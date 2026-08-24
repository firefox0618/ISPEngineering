# Prep-track

Цель трека: убрать базовый страх перед терминалом, сетевыми утилитами и лабораторной средой.

Продолжительность: `2 недели`, `12-16 часов`

## P1 Linux, CLI and tools

### Outcome

Студент:

- понимает, как устроен терминал;
- умеет двигаться по файловой системе;
- умеет запускать базовые сетевые команды;
- умеет сохранять вывод команд для анализа.

### Lessons

1. Знакомство с терминалом и prompt.
2. Навигация по файлам и каталогам.
3. SSH и базовая удаленная работа.
4. Сетевые утилиты на хосте.
5. Первая диагностика: IP, gateway, DNS.

### Lab

- `P1-L1`: Проверить и описать сетевое состояние рабочего хоста.

### Exit criteria

- студент сам показывает IP, mask, gateway, DNS;
- студент понимает, почему `ping` и `traceroute` нужны на разных шагах;
- студент может коротко описать, где искать проблему на хосте.

## P2 Lab environment and packet analysis

### Outcome

Студент:

- умеет открыть готовую лабораторию;
- не пугается интерфейса Packet Tracer;
- понимает, как использовать Wireshark на базовом уровне;
- видит разницу между ARP и ICMP в реальном трафике.

### Lessons

1. Packet Tracer basics.
2. GNS3/EVE-NG overview и когда что использовать.
3. Wireshark basics.
4. PC-Switch-PC topology walkthrough.
5. Как вести заметки по лабораторной.

### Labs

- `P2-L1`: PC-Switch-PC with ARP/ICMP verification.
- `P2-L2`: Wireshark capture of first ping.

### Exit criteria

- студент сам открывает лабу;
- студент запускает `ping` и показывает кадры/пакеты;
- студент не путает роль симулятора, эмулятора и анализатора трафика.

## Recommended artifacts to produce first

1. Theory notes for `P1`.
2. Diagram for host troubleshooting flow.
3. Packet Tracer file for `P2-L1`.
4. Wireshark checklist for `P2-L2`.
5. Mini-quiz for each module.

