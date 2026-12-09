---
title: 'exposed-sqlite-manager: SQLiteManager - Text Display'
cve: ''
severity: 中危
type: ''
vendor: ''
product: SQLiteManager
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/exposed-sqlite-manager.yaml
biupoc_url: https://poc.biu.life/ti/hEGe70KKBuYkbqLV0nl47VIlVV95W-8TZfuzlHghM1iu_b1pZA1F_TYMgWV-Spejm_6JjGhoP0CNUBJUAmutPm_aoiD0vQ
references:
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/exposed-sqlite-manager-2.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/exposed-sqlite-manager.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/Elsfa7-110/kenzer-templates
- https://github.com/0xmaximus/final_freaking_nuclei_templates
---

# exposed-sqlite-manager: SQLiteManager - Text Display

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hEGe70KKBuYkbqLV0nl47VIlVV95W-8TZfuzlHghM1iu_b1pZA1F_TYMgWV-Spejm_6JjGhoP0CNUBJUAmutPm_aoiD0vQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：SQLiteManager
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SQLiteManager panel contains inconsistent text display in title and text.

## PoC

```yaml
id: exposed-sqlite-manager

info:
  name: SQLiteManager - Text Display
  author: dhiyaneshDK
  severity: medium
  description: SQLiteManager panel contains inconsistent text display in title and text.
  reference:
    - https://www.exploit-db.com/ghdb/5003
  metadata:
    max-request: 3
  tags: misconfig,sqlite,edb,sqli,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'
      - '{{BaseURL}}/sqlite/'
      - '{{BaseURL}}/sqlitemanager/'

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '<title>SQLiteManager</title>'

      - type: status
        status:
          - 200
# digest: 490a0046304402205f8fdbd943c8e28ee5f53f8d8920227d714d0edf9d5d9966e2c70372b70e29df02205da944428fee2c479a22e7c0930608b2999bfdf80d181a814088b20d206ae94f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_exposed-sqlite-manager-sqlitemanager-text-display.yaml`](../../pocs/2025/2025_exposed-sqlite-manager-sqlitemanager-text-display.yaml)


## 参考链接

- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/exposed-sqlite-manager-2.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/exposed-sqlite-manager.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/Elsfa7-110/kenzer-templates
- https://github.com/0xmaximus/final_freaking_nuclei_templates
