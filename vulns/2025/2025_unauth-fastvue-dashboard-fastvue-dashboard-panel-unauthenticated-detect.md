---
title: 'unauth-fastvue-dashboard: Fastvue Dashboard Panel - Unauthenticated Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Fastvue Dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-fastvue-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/iZEJunhQm9SDBV2vPKtJdd4weXsH3XDYeEzbmLE5VlRspIvmmjTuAD5L-7pRzz9J78AHzemdUJo3_sRWar59bc-PGynY3VGzCrvXgmE50DuFF3uT
references:
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/Esonhugh/Nuclei-Template-Backup/blob/Backup/TEMPLATES-STATS.md
- https://github.com/zcyberseclab/zscan/blob/main/poc_stats.md
---

# unauth-fastvue-dashboard: Fastvue Dashboard Panel - Unauthenticated Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iZEJunhQm9SDBV2vPKtJdd4weXsH3XDYeEzbmLE5VlRspIvmmjTuAD5L-7pRzz9J78AHzemdUJo3_sRWar59bc-PGynY3VGzCrvXgmE50DuFF3uT) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Fastvue Dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Fastvue Dashboard panel was detected without authentication.

## PoC

```yaml
id: unauth-fastvue-dashboard

info:
  name: Fastvue Dashboard Panel - Unauthenticated Detect
  author: DhiyaneshDK
  severity: medium
  description: Fastvue Dashboard panel was detected without authentication.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.favicon.hash:-1117549627
  tags: panel,fastvue,unauth,misconfig,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/dashboard.aspx"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "<title>Fastvue Sophos Reporter</title>"
          - "<title>Fastvue Reporter for SonicWall</title>"
        condition: or

      - type: word
        part: body
        words:
          - "Dashboard"

      - type: status
        status:
          - 200
# digest: 490a00463044022069398a52fe86d4c2dd8bbc413afc4b8203f015400460c0f954c47a170098460e022078d37a8457620caeb4b1a81dc864a0d1d71084832c3b7fb6a6e4c5380cb92c2c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauth-fastvue-dashboard-fastvue-dashboard-panel-unauthenticated-detect.yaml`](../../pocs/2025/2025_unauth-fastvue-dashboard-fastvue-dashboard-panel-unauthenticated-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-fastvue-dashboard.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/Esonhugh/Nuclei-Template-Backup/blob/Backup/TEMPLATES-STATS.md
- https://github.com/zcyberseclab/zscan/blob/main/poc_stats.md
