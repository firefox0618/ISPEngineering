# Mini-ISP Capstone

## Purpose

Собрать учебный ISP-стенд, в котором связаны core, access и service layers.

## Reference topology

- `Core`: PE-P-P-PE
- `Services`: MPLS + VRF/L3VPN
- `Access`: PPPoE or IPoE subscribers
- `AAA`: RADIUS
- `Edge services`: CGNAT, IPv6 dual-stack
- `Operations`: Syslog, SNMP/metrics, service dashboard

## What the student must build

1. Underlay reachability.
2. MPLS/LDP in core.
3. VRF separation for at least two customers.
4. Basic subscriber access model.
5. RADIUS-backed authorization.
6. NAT for IPv4 subscribers.
7. IPv6 or dual-stack service path.
8. Minimum monitoring signals for device and service state.

## Fault injections

Финальный проект должен включать минимум 3 намеренные проблемы:

- ошибка в VRF import/export;
- абонентская AAA-проблема;
- ошибка в NAT или IPv6 upstream path.

## Required evidence

- финальная схема;
- IP/VLAN/VRF/AS plan;
- ключевые конфиги;
- доказательство работоспособности сервисов;
- troubleshooting journal по встроенным сбоям;
- краткая защита архитектуры.

## Success criteria

- student can explain the network end-to-end;
- student can localize failures by layer and service chain;
- student understands why each provider component exists.

