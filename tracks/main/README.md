# Main-track

Цель трека: довести студента до уровня `Junior ISP/NOC engineer`, который понимает сеть, умеет настраивать базовые сервисы и не теряется в диагностике.

Продолжительность: `12-16 недель`, `100-140 часов`

## M1 Network fundamentals and IP

- `Duration`: 2 weeks
- `Outcome`: база по сетевым сущностям, IP-адресации и типам трафика.
- `Lessons`:
  - LAN/WAN, host, switch, router.
  - MAC, IP, ports and protocol roles.
  - IPv4 addressing and masks.
  - CIDR and subnetting drills.
  - Unicast, broadcast, multicast, anycast.
- `Labs`:
  - ARP/ICMP observation.
  - Subnetting worksheet.
- `Exit`: студент считает подсети и объясняет путь пакета.

## M2 OSI and TCP/IP

- `Duration`: 1 week
- `Outcome`: студент читает сетевой стек и связывает протоколы с уровнями.
- `Lessons`:
  - OSI model.
  - TCP/IP model.
  - Encapsulation and decapsulation.
  - Reading a packet capture.
- `Labs`:
  - Ethernet -> IP -> TCP -> HTTP walkthrough in Wireshark.
- `Exit`: студент может разобрать один пакет по уровням.

## M3 Ethernet, switching, VLAN, STP

- `Duration`: 2 weeks
- `Outcome`: студент собирает базовую L2-сеть с сегментацией.
- `Lessons`:
  - MAC learning and forwarding.
  - Unknown unicast and flooding.
  - VLAN basics.
  - Trunking and 802.1Q.
  - STP fundamentals.
  - Router-on-a-stick overview.
- `Labs`:
  - VLAN isolation.
  - Trunk between switches.
  - Router-on-a-stick.
- `Exit`: студент сам настраивает VLAN и понимает, зачем нужен STP.

## M4 IPv4, subnetting, static routing

- `Duration`: 2 weeks
- `Outcome`: студент строит multi-router topology и понимает route selection.
- `Lessons`:
  - Route table anatomy.
  - Longest prefix match.
  - Static routes and default route.
  - Return path thinking.
- `Labs`:
  - 3-router static routing.
  - Broken route troubleshooting.
- `Exit`: студент объясняет, почему есть или нет reachability между сетями.

## M5 OSPF

- `Duration`: 2 weeks
- `Outcome`: студент поднимает базовый OSPF и проверяет adjacency.
- `Lessons`:
  - OSPF neighbor formation.
  - Router ID and areas.
  - LSA/LSDB basics.
  - Convergence and failure detection.
- `Labs`:
  - Single-area OSPF.
  - Link failure and reconvergence.
- `Exit`: студент использует базовый набор show-команд и понимает соседство.

## M6 BGP basics

- `Duration`: 2 weeks
- `Outcome`: студент понимает роль BGP в операторской среде и поднимает базовый peering.
- `Lessons`:
  - AS and BGP purpose.
  - eBGP vs iBGP.
  - Best path basics.
  - LOCAL_PREF and AS-PATH at junior depth.
  - Simple filtering mindset.
- `Labs`:
  - 2-AS eBGP.
  - Basic best path comparison.
- `Exit`: студент объясняет, почему выбран именно этот маршрут.

## M7 Network troubleshooting basics

- `Duration`: 2 weeks
- `Outcome`: студент диагностирует типовые проблемы методично, а не хаотично.
- `Lessons`:
  - Troubleshooting workflow.
  - Physical/L2/L3/control-plane checks.
  - Symptom vs root cause.
  - Writing notes during incidents.
  - Reading outputs under pressure.
- `Labs`:
  - Broken VLAN.
  - OSPF adjacency down.
  - Wrong static route / next-hop.
- `Exit`: студент проходит заранее подготовленный incident runbook.

## M8 NOC practices

- `Duration`: 2 weeks
- `Outcome`: студент понимает минимальный operational baseline для сети.
- `Lessons`:
  - NTP and time consistency.
  - Syslog basics.
  - SNMP basics.
  - Basic monitoring and alert interpretation.
  - Incident communication basics.
- `Labs`:
  - Configure Syslog target.
  - Poll device via SNMP.
  - Build simple service checklist.
- `Exit`: студент понимает, как увидеть проблему не только глазами пользователя, но и через operational signals.

## Main-track completion criteria

- Студент читает топологию и объясняет поток трафика.
- Студент настраивает VLAN, static routing, OSPF и базовый BGP.
- Студент диагностирует типовые L2/L3/control-plane проблемы.
- Студент понимает базовую operational дисциплину NOC.

См. итоговый проект: [job-ready-capstone.md](job-ready-capstone.md)

