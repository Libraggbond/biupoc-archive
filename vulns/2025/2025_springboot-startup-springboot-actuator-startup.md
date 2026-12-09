---
title: 'springboot-startup: Springboot Actuator startup'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Springboot Actuator
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-startup.yaml
biupoc_url: https://poc.biu.life/ti/JrlEFjixyaAsEWmkjzgShVmQm8bsC9Ba3sRld1htU3as6VQvLMjO8CtBOv7Ck1OdvBr7wxmrACadGg
references:
- https://www.baeldung.com/spring-boot-actuator-startup
- https://docs.spring.io/spring-boot/api/rest/actuator/startup.html
- https://github.com/alexey-lapin/spring-boot-startup-analyzer
- https://docs.spring.io/spring-boot/reference/actuator/endpoints.html
- https://stackoverflow.com/questions/66378139/spring-boot-2-4-3-actuator-startup-endpoint-not-found
- https://springframework.guru/actuator-in-spring-boot/
- https://www.baeldung.com/spring-boot-actuators
- https://github.com/spring-projects/spring-boot/issues/45637
---

# springboot-startup: Springboot Actuator startup

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JrlEFjixyaAsEWmkjzgShVmQm8bsC9Ba3sRld1htU3as6VQvLMjO8CtBOv7Ck1OdvBr7wxmrACadGg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Springboot Actuator
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The startup endpoint provides information about the application’s startup sequence.

## PoC

```yaml
id: springboot-startup

info:
  name: Springboot Actuator startup
  author: ELSFA7110
  severity: low
  description: The startup endpoint provides information about the application’s startup sequence.
  reference:
    - https://docs.spring.io/spring-boot/docs/current/actuator-api/htmlsingle/
  metadata:
    verified: true
    max-request: 2
  tags: misconfig,springboot,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/startup"
      - "{{BaseURL}}/actuator/startup"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "springBootVersion"
          - "startTime"
        condition: and

      - type: word
        part: header
        words:
          - "application/json"
          - "application/vnd.spring-boot.actuator"
          - "application/vnd.spring-boot.actuator.v1+json"
          - "application/vnd.spring-boot.actuator.v2+json"
          - "application/vnd.spring-boot.actuator.v3+json"
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a0047304502205822f610902c7442f0346b163e54893089cdb3f212f593e26271181e9d1b261c022100e60c7494bd55d7d47b081a1027be734a79a940d6cc6a651966d4ad7206859cfb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_springboot-startup-springboot-actuator-startup.yaml`](../../pocs/2025/2025_springboot-startup-springboot-actuator-startup.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-startup.yaml
- https://www.baeldung.com/spring-boot-actuator-startup
- https://docs.spring.io/spring-boot/api/rest/actuator/startup.html
- https://github.com/alexey-lapin/spring-boot-startup-analyzer
- https://docs.spring.io/spring-boot/reference/actuator/endpoints.html
- https://stackoverflow.com/questions/66378139/spring-boot-2-4-3-actuator-startup-endpoint-not-found
- https://springframework.guru/actuator-in-spring-boot/
- https://www.baeldung.com/spring-boot-actuators
- https://github.com/spring-projects/spring-boot/issues/45637
