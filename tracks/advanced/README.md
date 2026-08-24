# Advanced-track

Цель трека: перевести студента из job-ready базы в провайдерскую специализацию с пониманием core, access и service layers.

Продолжительность: `10-14 недель`, `90-130 часов`

## A1 MPLS + LDP

- `Outcome`: студент понимает label switching и зависимость MPLS от underlay.
- `Topics`: FEC, label, LER/LSR, LFIB, PHP, LDP neighbors.
- `Lab`: PE-P-P-PE with label verification.

## A2 VRF + MPLS L3VPN

- `Outcome`: студент понимает customer separation and overlapping prefixes.
- `Topics`: VRF, RD, RT, VPNv4, MP-BGP.
- `Lab`: two customers with overlapping subnets.

## A3 Access network fundamentals

- `Outcome`: студент понимает абонентскую цепочку от access до сервиса.
- `Topics`: PPPoE, IPoE, DHCP relay, VLAN-per-subscriber, QinQ.
- `Lab`: subscriber path walkthrough.

## A4 BNG/BRAS basics

- `Outcome`: студент понимает роль BNG в управлении абонентскими сессиями.
- `Topics`: subscriber sessions, policy attachment, service edge basics.
- `Lab`: basic PPPoE server and subscriber profile.

## A5 RADIUS/AAA

- `Outcome`: студент связывает access и AAA в единую операционную логику.
- `Topics`: authentication, authorization, accounting, service profiles.
- `Lab`: FreeRADIUS integration with subscriber access.

## A6 CGNAT

- `Outcome`: студент понимает address conservation, port allocation and logging.
- `Topics`: NAT/PAT, shared address space, logging implications.
- `Lab`: multi-subscriber NAT verification.

## A7 IPv6 + dual-stack

- `Outcome`: студент строит базовую dual-stack связанность и понимает IPv6 access/service impact.
- `Topics`: addressing, SLAAC, DHCPv6, OSPFv3 or basic routing, PD overview.
- `Lab`: IPv6 reachability and dual-stack validation.

## A8 ISP security

- `Outcome`: студент понимает базовый набор operator-grade protections.
- `Topics`: DHCP snooping, ACL, anti-spoofing, bogon filters, max-prefix, control-plane discipline.
- `Lab`: protective controls on access and edge.

## A9 ISP monitoring and observability

- `Outcome`: студент видит не только устройства, но и состояние сервисов.
- `Topics`: NetFlow/IPFIX, Syslog pipelines, dashboards, alerts, service checks.
- `Lab`: simple provider dashboard and signal correlation.

## A10 Mini-ISP final project

- `Outcome`: студент собирает и защищает учебный mini-ISP.
- `Topics`: integration of core, access, AAA, NAT, IPv6 and monitoring.
- `Lab`: full capstone.

## Advanced-track completion criteria

- Студент понимает зависимость `underlay -> control plane -> service plane`.
- Студент может объяснить путь абонента от access до внешней сети.
- Студент видит связку `core + access + AAA + NAT + monitoring`.

См. итоговый проект: [mini-isp-capstone.md](mini-isp-capstone.md)

