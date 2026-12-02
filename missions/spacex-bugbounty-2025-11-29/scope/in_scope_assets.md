# SpaceX/Starlink Bug Bounty -- In-Scope Assets

## Domains (Wildcard)
- *.spacex.com (EXCEPT shop.spacex.com)
- *.starlink.com (EXCEPT gear.starlink.com, customer.*.isp.starlink.com)
- *.starlinkisp.net (EXCEPT customer.*.pop.starlinkisp.net)

## Explicit In-Scope IP Ranges (IPv4)
4.7.106.0/28
4.34.86.130/31
4.34.86.132/31
4.34.86.134/32
63.208.93.16/29
66.9.191.192/28
135.129.252.112/31
135.129.254.0/24
164.152.165.0/24
192.31.242.0/23
199.175.188.0/24
206.214.224.139/32
206.214.224.233/32
206.214.229.128/27
206.214.229.4/30
206.214.239.8/30

## Explicit In-Scope IP Ranges (IPv6)
2620:134:b000::/40

## Explicitly OUT OF SCOPE (IPv4)
66.9.188.0/24
66.9.189.0/24
66.9.190.0/24
74.245.192.0/19
75.78.128.0/17
179.65.224.0/21
192.31.242.107
192.31.242.108
192.31.242.109
192.31.242.111
192.31.242.112
192.31.242.113
192.31.242.115
192.31.242.116
192.31.242.120
206.214.228.0/22
216.255.176.0/20

## Explicitly OUT OF SCOPE (IPv6)
2605:59c7:9000::/36
2606:ee40:4000::/34
2606:ee40:8000::/35

## Explicitly OUT OF SCOPE (Domains)
shop.spacex.com
gear.starlink.com
customer.*.isp.starlink.com
customer.*.pop.starlinkisp.net

## Mobile Apps (In Scope)
- Official Starlink iOS App (App Store)
- Official Starlink Android App (Google Play)

## Hardware Targets (Report to vulnerabilityreporting@spacex.com)
- Starlink Dish (user-owned)
- Starlink Router (user-owned)
- Starlink hardware you are authorized to test

## Reporting Channels
- Web/Network findings: Bugcrowd platform (https://bugcrowd.com/engagements/spacex)
- Hardware/Satellite findings: vulnerabilityreporting@spacex.com (GPG encrypted)
- GPG Key: https://starlink.com/.well-known/publickey.txt