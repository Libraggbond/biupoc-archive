---
title: 'pdi-device-page: PDI Intellifuel - Device Page'
cve: ''
severity: 低危
type: ''
vendor: ''
product: PDI Intellifuel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/pdi-device-page.yaml
biupoc_url: https://poc.biu.life/ti/wX8Gn4l6Y7NmxZmdhoEjyKX-gPFQEaHHPK3Nqkzirroos9PMHqLfWzYeCD-MhvduRtQGO5WqatAQDaPRxhbd9WQ
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/pdi-device-page.yaml
- https://www.pdisoftware.com/pdi-intellifuel/
- https://pditechnologies.com/
- https://kontactr.com/website/index.php/site/intellifuel.net
---

# pdi-device-page: PDI Intellifuel - Device Page

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wX8Gn4l6Y7NmxZmdhoEjyKX-gPFQEaHHPK3Nqkzirroos9PMHqLfWzYeCD-MhvduRtQGO5WqatAQDaPRxhbd9WQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：PDI Intellifuel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: pdi-device-page

info:
  name: PDI Intellifuel - Device Page
  author: DhiyaneshDk
  severity: low
  reference:
    - https://www.facebook.com/photo?fbid=629130339257489&set=a.467014098802448
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"PDI Intellifuel"
  tags: exposure,pdi,intellifuel,panel,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/index.php"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Intellifuel Device page'

      - type: status
        status:
          - 200
# digest: 4a0a0047304502202df9ca0d0c86b932b3a2da66ba4f97c143a1a7a502214f9b1ff742283cd073fe022100a4a442ff8664e06a7f671b2c1a28a3cd6cc9ea0b0ab61138a5de80f65bedc4cc:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_pdi-device-page-pdi-intellifuel-device-page.yaml`](../../pocs/2025/2025_pdi-device-page-pdi-intellifuel-device-page.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/pdi-device-page.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/pdi-device-page.yaml
- https://www.pdisoftware.com/pdi-intellifuel/
- https://pditechnologies.com/
- https://kontactr.com/website/index.php/site/intellifuel.net
