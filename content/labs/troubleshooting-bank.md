# Troubleshooting Bank

Этот файл содержит сценарии для модулей диагностики и финальных проектов.

## Main-track scenarios

### T1 Wrong IP or mask on host

- Симптом: `ping` до gateway не проходит.
- Где искать: IP settings, mask, gateway.
- Навык: начинать с простых фактов.

### T2 VLAN mismatch

- Симптом: хосты на разных коммутаторах в одном логическом сегменте не видят друг друга.
- Где искать: VLAN membership, access/trunk configuration.
- Навык: проверка L2 сегментации.

### T3 Trunk not carrying required VLAN

- Симптом: локально VLAN работает, через соседний switch нет.
- Где искать: allowed VLAN list, tagging, native VLAN mismatch.
- Навык: читать границу между локальным и транзитным сегментом.

### T4 Wrong default gateway

- Симптом: локальная сеть доступна, удаленная нет.
- Где искать: host gateway, SVI/router address.
- Навык: отличать локальную и межсетевую проблему.

### T5 Static route missing

- Симптом: путь в одну сторону есть, в обратную нет.
- Где искать: route table на каждом роутере.
- Навык: проверка симметрии маршрутизации.

### T6 OSPF neighbor down

- Симптом: нет adjacency.
- Где искать: area, network type, hello/dead timers, passive interface, authentication.
- Навык: системная проверка control plane.

### T7 OSPF route not installed

- Симптом: neighbor есть, а нужного маршрута нет.
- Где искать: LSDB, network statement, interface state, summarization assumptions.
- Навык: не останавливаться на первом "вроде бы все поднято".

### T8 BGP session idle/active

- Симптом: peering не поднимается.
- Где искать: IP reachability, AS number, update-source, TTL assumptions, policy.
- Навык: разделять transport reachability и BGP policy.

### T9 Wrong BGP best path

- Симптом: маршрут есть, но выбирается не тот.
- Где искать: LOCAL_PREF, AS-PATH, next-hop reachability.
- Навык: читать атрибуты, а не угадывать.

### T10 Missing logs or wrong time

- Симптом: событие есть, но в логах хаос.
- Где искать: NTP and Syslog server reachability/config.
- Навык: operational hygiene.

## Advanced-track scenarios

### T11 LDP down inside MPLS core

- Симптом: IP reachability есть, MPLS forwarding не работает.
- Где искать: IGP reachability, LDP neighbors, label bindings.
- Навык: понимать зависимость MPLS от underlay.

### T12 Wrong VRF import/export

- Симптом: клиентские маршруты не видны в нужной VRF.
- Где искать: RD/RT, MP-BGP VPNv4 exchange.
- Навык: разделение control plane VPN и customer routing.

### T13 PPPoE session not established

- Симптом: абонент не получает сессию.
- Где искать: VLAN chain, access interface, PPPoE service, authentication.
- Навык: читать сервисную цепочку целиком.

### T14 RADIUS reject or timeout

- Симптом: клиент не авторизуется.
- Где искать: shared secret, policy, user profile, reachability, accounting path.
- Навык: end-to-end access troubleshooting.

### T15 CGNAT translation missing

- Симптом: частный адрес есть, в интернет трафик не выходит.
- Где искать: NAT pool, rules, state table, return traffic.
- Навык: проверка service edge.

### T16 IPv6 works locally but not upstream

- Симптом: link-local и SLAAC есть, наружу трафика нет.
- Где искать: default route, RA, upstream prefix, firewall.
- Навык: не путать локальную и глобальную IPv6 связанность.

