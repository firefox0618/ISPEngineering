# Job-ready Capstone

## Purpose

Подтвердить, что студент готов к первой роли `Junior ISP/NOC engineer`.

## Scenario

Студент получает небольшую учебную сеть с:

- двумя коммутаторами;
- тремя маршрутизаторами;
- несколькими пользовательскими подсетями;
- OSPF в underlay;
- простым eBGP peering на edge;
- базовыми operational сервисами: `NTP`, `Syslog`, `SNMP`.

## What the student must do

1. Прочитать и дополнить схему сети.
2. Настроить VLAN и транк.
3. Настроить inter-VLAN routing.
4. Поднять статическую или динамическую связанность там, где это требуется.
5. Настроить OSPF.
6. Поднять базовый BGP peering.
7. Проверить NTP/Syslog/SNMP.
8. Пройти 2-3 встроенные неисправности и документировать диагностику.

## Required evidence

- схема с подписями;
- IP plan;
- ключевые конфиги;
- вывод команд проверки;
- короткий troubleshooting log;
- финальная проверка end-to-end reachability.

## Evaluation rubric

- `Network correctness` — связность и корректная конфигурация.
- `Protocol understanding` — OSPF/BGP объяснены без путаницы.
- `Operational hygiene` — верификация и заметки сделаны аккуратно.
- `Troubleshooting` — студент быстро локализует хотя бы основные проблемы.

