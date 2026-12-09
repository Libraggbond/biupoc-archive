---
title: 'dns-zone-transfer-any: DNS Zone Transfer Allowed to Any Host'
cve: ''
severity: 高危
type: ''
vendor: ''
product: dns-zone-transfer-any
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/dns-zone-transfer-any.yaml
biupoc_url: https://poc.biu.life/ti/xGn1Cul2TDQqH4oqyeEa0s4LpKtWaSCilzrAPPNCAkh7zmpvW2XKF5FC6shhQeWiKI7cQZ0jK0s-wR_-gkkjveYoZn7aLnwGl4zwV7o
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/dns-zone-transfer-any.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://en.wikipedia.org/wiki/DNS_zone_transfer
- https://blog.securelayer7.net/dns-zone-transfer-vulnerability-penetration-testing/
- https://nmap.org/nsedoc/scripts/dns-zone-transfer.html
- https://learn.microsoft.com/en-us/services-hub/microsoft-engage-center/health/remediation-steps-ad/configure-all-dns-zones-only-to-allow-zone-transfers-to-specified-ip-addresses
- https://developers.cloudflare.com/dns/zone-setups/zone-transfers/
- https://www.f5.com/glossary/dns-zone-transfer
---

# dns-zone-transfer-any: DNS Zone Transfer Allowed to Any Host

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xGn1Cul2TDQqH4oqyeEa0s4LpKtWaSCilzrAPPNCAkh7zmpvW2XKF5FC6shhQeWiKI7cQZ0jK0s-wR_-gkkjveYoZn7aLnwGl4zwV7o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：dns-zone-transfer-any
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

DNS Zone Transfer configured with "allow-transfer { any; };" allowed unrestricted zone transfers.This exposed sensitive details like hostnames, network structure, and system data that attackers could use for reconnaissance and further attacks.

## PoC

```yaml
id: dns-zone-transfer-any

info:
  name: DNS Zone Transfer Allowed to Any Host
  author: songyaeji
  severity: high
  description: |
    DNS Zone Transfer configured with "allow-transfer { any; };" allowed unrestricted zone transfers.This exposed sensitive details like hostnames, network structure, and system data that attackers could use for reconnaissance and further attacks.
  reference:
    - https://isms.kisa.or.kr
  tags: linux,local,kisa,audit,compliance

self-contained: true

code:
  - engine:
      - bash
    source: |
      grep -E 'allow-transfer' /etc/named.conf 2>/dev/null || echo "no-allow-transfer"

    matchers:
      - type: regex
        part: code_1_response
        regex:
          - 'allow-transfer\s*\{\s*any;\s*\}'
# digest: 490a00463044022037476af6ea98c17d43d75d3cb57874705aeba154fd8e7ef8859748eafab0ebf702200a0d472b83fe677c4c703d4b82307a6c8b65f57418c549a3ad46b6cc13547206:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_dns-zone-transfer-any-dns-zone-transfer-allowed-to-any-host.yaml`](../../pocs/2025/2025_dns-zone-transfer-any-dns-zone-transfer-allowed-to-any-host.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/dns-zone-transfer-any.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://en.wikipedia.org/wiki/DNS_zone_transfer
- https://blog.securelayer7.net/dns-zone-transfer-vulnerability-penetration-testing/
- https://nmap.org/nsedoc/scripts/dns-zone-transfer.html
- https://learn.microsoft.com/en-us/services-hub/microsoft-engage-center/health/remediation-steps-ad/configure-all-dns-zones-only-to-allow-zone-transfers-to-specified-ip-addresses
- https://developers.cloudflare.com/dns/zone-setups/zone-transfers/
- https://www.f5.com/glossary/dns-zone-transfer
