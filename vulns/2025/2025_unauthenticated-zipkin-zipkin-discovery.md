---
title: 'unauthenticated-zipkin: Zipkin Discovery'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Zipkin Discovery
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauthenticated-zipkin.yaml
biupoc_url: https://poc.biu.life/ti/7lkH29uudpBW_Eat99lNLmwpwcjnPqp8S81oCfamWpk54KT0mkfCZRane4sdIxwtz91vDFAw88PmE9mq
references:
- https://www.scribd.com/document/750003702/nykaa
- https://www.ddosi.org/one-fox-v5/
- https://github.com/projectdiscovery/nuclei-templates
- https://zipkin.io/
- https://github.com/openzipkin/zipkin
- https://stackoverflow.com/questions/47343439/microservice-not-able-to-locate-zipkin-service-using-discovery-server
- https://docs.spring.io/spring-cloud-sleuth/docs/current-SNAPSHOT/reference/html/project-features.html
- https://github.com/spring-cloud/spring-cloud-sleuth/issues/805
---

# unauthenticated-zipkin: Zipkin Discovery

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7lkH29uudpBW_Eat99lNLmwpwcjnPqp8S81oCfamWpk54KT0mkfCZRane4sdIxwtz91vDFAw88PmE9mq) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Zipkin Discovery
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Unauthenticated access to Zipkin was discovered.

## PoC

```yaml
id: unauthenticated-zipkin

info:
  name: Zipkin Discovery
  author: dhiyaneshDk
  severity: high
  description: Unauthenticated access to Zipkin was discovered.
  reference:
    - https://zipkin.io/
  metadata:
    max-request: 1
  tags: unauth,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/config.json"

    matchers-condition: and
    matchers:
      - type: status
        status:
          - 200

      - type: word
        words:
          - 'application/json'
        part: header

      - type: word
        words:
          - environment
          - defaultLookback
        part: body
        condition: and
# digest: 490a0046304402205dea6ad9e185454bd442adb6c27245d55123b16dea6df10220aac8b55ad4e2ce02207c9d4c98b75bf20adeca2c92c91001df147da9892d6af48da8bc285cb37221bb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauthenticated-zipkin-zipkin-discovery.yaml`](../../pocs/2025/2025_unauthenticated-zipkin-zipkin-discovery.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauthenticated-zipkin.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://www.ddosi.org/one-fox-v5/
- https://github.com/projectdiscovery/nuclei-templates
- https://zipkin.io/
- https://github.com/openzipkin/zipkin
- https://stackoverflow.com/questions/47343439/microservice-not-able-to-locate-zipkin-service-using-discovery-server
- https://docs.spring.io/spring-cloud-sleuth/docs/current-SNAPSHOT/reference/html/project-features.html
- https://github.com/spring-cloud/spring-cloud-sleuth/issues/805
