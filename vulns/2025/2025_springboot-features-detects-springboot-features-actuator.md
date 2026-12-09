---
title: 'springboot-features: Detects Springboot Features Actuator'
cve: ''
severity: 低危
type: ''
vendor: ''
product: springboot-features
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-features.yaml
biupoc_url: https://poc.biu.life/ti/B9VUdtGP_5kX25bLLadAugchPvgZANsoK2A2avoTj0nErnJ2xZmzli7qzULpF2mxlUMW6x8Z2lJwebCTkerMYd8OUPs
references:
- https://docs.spring.io/spring-boot/reference/actuator/index.html
- https://www.baeldung.com/spring-boot-actuators
- https://docs.spring.io/spring-boot/docs/3.2.0/reference/html/actuator.html
- https://www.geeksforgeeks.org/java/spring-boot-actuator/
- https://medium.com/@jaouadirabeb/spring-boot-actuator-in-spring-boot-3-x-a49d30e20245
- https://panlw.github.io/15431573797418.html
---

# springboot-features: Detects Springboot Features Actuator

> 数据来源：[BiuPoC](https://poc.biu.life/ti/B9VUdtGP_5kX25bLLadAugchPvgZANsoK2A2avoTj0nErnJ2xZmzli7qzULpF2mxlUMW6x8Z2lJwebCTkerMYd8OUPs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：springboot-features
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Springboot Features Actuator is exposed.

## PoC

```yaml
id: springboot-features

info:
  name: Detects Springboot Features Actuator
  author: DhiyaneshDK
  severity: low
  description: Springboot Features Actuator is exposed.
  metadata:
    verified: true
    max-request: 2
    shodan-query: title:"Eureka"
  tags: misconfig,springboot,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/features"
      - "{{BaseURL}}/actuator/features"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"enabled":['
          - '"disabled":['
        condition: and

      - type: word
        part: header
        words:
          - "application/json"
          - "application/vnd.spring-boot.actuator"
          - "application/vnd.spring-boot.actuator.v1+json"
        condition: or

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100d88051a9e35b7a6c17adbb001d60f28c56140c58e8360bb711116a78afcd7b19022100ab55335d35a73e5b68ce13ac406abb5f027795c6033a95583f483e23a7e23f5f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_springboot-features-detects-springboot-features-actuator.yaml`](../../pocs/2025/2025_springboot-features-detects-springboot-features-actuator.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-features.yaml
- https://docs.spring.io/spring-boot/reference/actuator/index.html
- https://www.baeldung.com/spring-boot-actuators
- https://docs.spring.io/spring-boot/docs/3.2.0/reference/html/actuator.html
- https://www.geeksforgeeks.org/java/spring-boot-actuator/
- https://medium.com/@jaouadirabeb/spring-boot-actuator-in-spring-boot-3-x-a49d30e20245
- https://panlw.github.io/15431573797418.html
