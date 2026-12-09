---
title: 'moleculer-microservices: Moleculer Microservices Project'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Moleculer Microservices
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/moleculer-microservices.yaml
biupoc_url: https://poc.biu.life/ti/HQhTd6K1BWlBmBXP6PpaA6Z5GgicKwH3vG9dieckZoKr4HX30ECk8pzHkKouZPhBNZVW5sgFeetq5gw8p-Dq3g
references:
- https://moleculer.services/
- https://github.com/moleculerjs/moleculer
- https://moleculer.services/docs/0.14/index.html
- https://github.com/moleculerjs/moleculer-template-project-typescript
- https://github.com/moleculerjs/moleculer-realworld-example-app
- https://moleculer.services/docs/0.12/usage.html
- https://www.traversymedia.com/blog/microservices-crash-course
- https://www.merixstudio.com/blog/microservices-nodejs-moleculer
- https://github.com/moleculerjs
- https://www.youtube.com/watch?v=fEDT4lWWe9g
---

# moleculer-microservices: Moleculer Microservices Project

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HQhTd6K1BWlBmBXP6PpaA6Z5GgicKwH3vG9dieckZoKr4HX30ECk8pzHkKouZPhBNZVW5sgFeetq5gw8p-Dq3g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Moleculer Microservices
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Moleculer microservice was able to be accessed with no required authentication in place.

## PoC

```yaml
id: moleculer-microservices

info:
  name: Moleculer Microservices Project
  author: pussycat0x
  severity: low
  description: |
    Moleculer microservice was able to be accessed with no required authentication in place.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Moleculer Microservices Project"
  tags: misconfig,microservice,moleculer,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Moleculer Microservices Project"
          - "Service/Action name"
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a004730450220280df97ea4e874f5e89565abe56d48acb41bc4544b078b22bc54bf19334ec869022100de72a7a59531381610e930558c4630d938557e048cad20bd7a38a1da69f1732d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_moleculer-microservices-moleculer-microservices-project.yaml`](../../pocs/2025/2025_moleculer-microservices-moleculer-microservices-project.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/moleculer-microservices.yaml
- https://moleculer.services/
- https://github.com/moleculerjs/moleculer
- https://moleculer.services/docs/0.14/index.html
- https://github.com/moleculerjs/moleculer-template-project-typescript
- https://github.com/moleculerjs/moleculer-realworld-example-app
- https://moleculer.services/docs/0.12/usage.html
- https://www.traversymedia.com/blog/microservices-crash-course
- https://www.merixstudio.com/blog/microservices-nodejs-moleculer
- https://github.com/moleculerjs
- https://www.youtube.com/watch?v=fEDT4lWWe9g
