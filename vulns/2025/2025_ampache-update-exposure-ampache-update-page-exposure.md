---
title: 'ampache-update-exposure: Ampache Update Page Exposure'
cve: ''
severity: 低危
type: ''
vendor: ampache
product: Ampache
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ampache-update-exposure.yaml
biupoc_url: https://poc.biu.life/ti/X9p0l1vmdyoIjxBtmqv-acMRcnhyImKyLjeyhkRQWkiDHKiZHsBsEFHpZ3rFaqfMe932cps4hfeJVHvLEg-6kQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ampache-update-exposure.yaml
---

# ampache-update-exposure: Ampache Update Page Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/X9p0l1vmdyoIjxBtmqv-acMRcnhyImKyLjeyhkRQWkiDHKiZHsBsEFHpZ3rFaqfMe932cps4hfeJVHvLEg-6kQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Ampache
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ampache update page is exposed.

## PoC

```yaml
id: ampache-update-exposure

info:
  name: Ampache Update Page Exposure
  author: ritikchaddha
  severity: low
  description: Ampache update page is exposed.
  classification:
    cpe: cpe:2.3:a:ampache:ampache:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: ampache
    product: ampache
    shodan-query: http.html:"Ampache Update"
  tags: misconfig,ampache,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/update.php"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Ampache Update"
        case-insensitive: true

      - type: word
        part: body
        words:
          - "No Update Needed"
          - "No updates needed"
        negative: true

      - type: status
        status:
          - 200
# digest: 4b0a004830460221008966b28a6120a172f621523b1da06bc65ac5e78c1e47133d9a91fe8ad0dae91a022100e452eee22fb846323e51c7432b67f98503d4be9cb403ac5d438d84051640f2ca:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ampache-update-exposure-ampache-update-page-exposure.yaml`](../../pocs/2025/2025_ampache-update-exposure-ampache-update-page-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ampache-update-exposure.yaml
