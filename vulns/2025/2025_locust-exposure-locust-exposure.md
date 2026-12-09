---
title: 'locust-exposure: Locust Exposure'
cve: ''
severity: 中危
type: ''
vendor: locust
product: locust
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/locust-exposure.yaml
biupoc_url: https://poc.biu.life/ti/6TyLVV78Fd0gSDjqXoBwogXWKQJwsCKTvXdhaCQ2MOl2Y5A1SpybjszlygfvVP0
references:
- https://s4e.io/tools/locust-exposure-scanner
- https://www.scribd.com/document/750003702/nykaa
---

# locust-exposure: Locust Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6TyLVV78Fd0gSDjqXoBwogXWKQJwsCKTvXdhaCQ2MOl2Y5A1SpybjszlygfvVP0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：locust
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Locust is exposed.

## PoC

```yaml
id: locust-exposure

info:
  name: Locust Exposure
  author: DhiyaneshDK,bhutch
  severity: medium
  description: Locust is exposed.
  classification:
    cpe: cpe:2.3:a:locust:locust:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: locust
    product: locust
    shodan-query: title:"Locust"
  tags: exposure,locust,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: regex
        part: body
        regex:
          - '<title>Locust(?: for.+)?</title>'

      - type: word
        part: body
        words:
          - 'locust.js'
          - 'Charts</a>'
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a0047304502203e571b6a2f9256998c85346ca255c42f07a05f7a763172cba927d367c7cf6fc5022100efbaadf47db1bad52b61ca147b36b58f195f2e9724341fd1002f9d66e40a2910:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_locust-exposure-locust-exposure.yaml`](../../pocs/2025/2025_locust-exposure-locust-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/locust-exposure.yaml
- https://s4e.io/tools/locust-exposure-scanner
- https://www.scribd.com/document/750003702/nykaa
