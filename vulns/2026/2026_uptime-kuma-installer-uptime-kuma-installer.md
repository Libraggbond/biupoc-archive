---
title: 'uptime-kuma-installer: Uptime Kuma - Installer'
cve: ''
severity: 高危
type: ''
vendor: louislam
product: Uptime Kuma
published: '2026-06-17'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/uptime-kuma-installer.yaml
biupoc_url: https://poc.biu.life/ti/B8RXv9ivOKq8SXuj17FQIByGAEZvD0iCa8F3OSxbcaNpU5N3hreLqbMSgpnY7kRw0mhyF171VmDphLQ
references: []
---

# uptime-kuma-installer: Uptime Kuma - Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/B8RXv9ivOKq8SXuj17FQIByGAEZvD0iCa8F3OSxbcaNpU5N3hreLqbMSgpnY7kRw0mhyF171VmDphLQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Uptime Kuma
- **收录日期**：2026-06-17
- **PoC 状态**：Public

## 描述

Detected Uptime Kuma setup page is publicly accessible with needSetup enabled, allowing unauthenticated users to complete installation and gain full admin access by access /setup-database.

## PoC

```yaml
id: uptime-kuma-installer

info:
  name: Uptime Kuma - Installer
  author: 0x_Akoko
  severity: high
  description: |
   Detected Uptime Kuma setup page is publicly accessible with needSetup enabled, allowing unauthenticated users to complete installation and gain full admin access by access /setup-database.
  reference:
    - https://github.com/louislam/uptime-kuma
  metadata:
    verified: true
    max-request: 1
    vendor: louislam
    product: uptime-kuma
    fofa-query: app="Uptime-Kuma"
    shodan-query: http.title:"Uptime Kuma"
  tags: exposure,setup,installer,uptime-kuma

http:
  - method: GET
    path:
      - "{{BaseURL}}/setup-database-info"

    matchers:
      - type: dsl
        dsl:
          - 'contains_all(body, "\"needSetup\":true", "runningSetup", "isEnabledEmbeddedMariaDB")'
          - 'contains(content_type, "application/json")'
          - 'status_code == 200'
        condition: and
# digest: 4a0a004730450220016fed0fab49f683c64aa02266dc43f6cd3994dc7ee2206d15baa4a336c029ff022100fcd5eae0c24fded7cd1750cbefc2808b01f2b07ed3abe397b60de8b5f09121bb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_uptime-kuma-installer-uptime-kuma-installer.yaml`](../../pocs/2026/2026_uptime-kuma-installer-uptime-kuma-installer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/uptime-kuma-installer.yaml
- 无
