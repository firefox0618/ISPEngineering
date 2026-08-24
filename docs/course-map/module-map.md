# Module Map

## Prep-track

| Module | Duration | Outcome | Core labs | Exit criteria |
| --- | --- | --- | --- | --- |
| P1 Linux, CLI and tools | 1 week | Студент уверенно работает в терминале и понимает базовые команды | Linux navigation, IP config inspection | Самостоятельно собирает базовую диагностику хоста |
| P2 Lab environment and packet analysis | 1 week | Студент умеет открыть Packet Tracer/GNS3/EVE-NG и читать базовый трафик | PC-Switch-PC, Wireshark capture | Сам открывает лабу и подтверждает ICMP/ARP path |

## Main-track

| Module | Duration | Outcome | Core labs | Exit criteria |
| --- | --- | --- | --- | --- |
| M1 Network fundamentals and IP | 2 weeks | Понимает базовые сетевые сущности, типы трафика и IP-адресацию | ARP/ICMP lab, subnetting drills | Объясняет путь пакета и считает подсети |
| M2 OSI and TCP/IP | 1 week | Соотносит протоколы с уровнями и читает инкапсуляцию | HTTP capture in Wireshark | Показывает Ethernet -> IP -> TCP -> app layers |
| M3 Ethernet, switching, VLAN, STP | 2 weeks | Настраивает VLAN, trunk, basic STP behavior | VLAN isolation, trunking, router-on-a-stick | Уверенно строит сегментированную L2 сеть |
| M4 IPv4, subnetting, static routing | 2 weeks | Строит multi-router topology и настраивает static routing | 3-router static routing | Понимает route table и longest prefix match |
| M5 OSPF | 2 weeks | Настраивает single-area OSPF и читает neighbor/LSDB state | OSPF adjacency, failover, stub intro | Проверяет соседство и convergence |
| M6 BGP basics | 2 weeks | Понимает eBGP/iBGP, route selection и базовые атрибуты | 2-AS eBGP, 3-router iBGP | Объясняет best path и делает базовую фильтрацию |
| M7 Network troubleshooting basics | 2 weeks | Диагностирует типовые L2/L3/control-plane проблемы | Broken VLAN, OSPF down, wrong next-hop | Идет по диагностическому runbook без хаоса |
| M8 NOC practices | 2 weeks | Понимает NTP, Syslog, SNMP и базовый operational workflow | Syslog setup, SNMP polling, simple dashboard | Формирует базовый операционный контроль сети |

## Advanced-track

| Module | Duration | Outcome | Core labs | Exit criteria |
| --- | --- | --- | --- | --- |
| A1 MPLS + LDP | 1 week | Понимает labels, FEC, LFIB и LDP dependency | PE-P-P-PE | Проверяет label switching |
| A2 VRF + MPLS L3VPN | 1 week | Понимает RD/RT и изоляцию клиентов | Overlapping subnets with VRF | Поднимает basic L3VPN |
| A3 Access network fundamentals | 1 week | Понимает PPPoE, IPoE, DHCP relay, QinQ | Subscriber access chain | Объясняет абонентский поток |
| A4 BNG/BRAS basics | 1 week | Понимает subscriber session control | Basic PPPoE server | Проверяет базовую абонентскую сессию |
| A5 RADIUS/AAA | 1 week | Интегрирует AAA-сервис в access flow | FreeRADIUS integration | Валидирует authz/authc/accounting |
| A6 CGNAT | 1 week | Понимает address conservation и logging requirements | NAT pool lab | Проверяет трансляцию нескольких клиентов |
| A7 IPv6 + dual-stack | 1 week | Настраивает базовую IPv6 связанность и dual-stack | SLAAC and dual-stack lab | Понимает coexistence IPv4/IPv6 |
| A8 ISP security | 1 week | Применяет L2/L3/operator protections | DHCP snooping, ACL, bogon filters | Выстраивает базовую защиту edge/core |
| A9 ISP monitoring and observability | 1 week | Видит состояние услуг, а не только устройств | NetFlow, dashboard, alerting | Читает сервисные симптомы и сигналы |
| A10 Mini-ISP capstone | 2-3 weeks | Собирает учебный ISP end-to-end | Core + access + services | Защищает итоговую схему и демонстрирует сервисы |

