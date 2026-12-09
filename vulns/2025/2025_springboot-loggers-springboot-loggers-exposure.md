---
title: 'springboot-loggers: Springboot Loggers - Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: springboot loggers
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-loggers.yaml
biupoc_url: https://poc.biu.life/ti/W-5J1jm8QUguTGV-NX-G87lNXKMSTGQmmDOKT7_ZChYyTubbCTENognL3Ow0M4yPHb_daiYgOzO7hVIe3g
references:
- https://docs.spring.io/spring-boot/reference/actuator/loggers.html
- https://www.baeldung.com/spring-boot-changing-log-level-at-runtime
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-loggers.yaml
- https://medium.com/@AlexanderObregon/the-mechanics-of-logging-in-spring-boot-7e4b743626fd
- https://last9.io/blog/a-guide-to-spring-boot-logging/
- https://docs.spring.io/spring-boot/api/rest/actuator/loggers.html
- https://ryanharrison.co.uk/2021/01/30/dynamically-change-log-level-runtime-spring-boot.html
---

# springboot-loggers: Springboot Loggers - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/W-5J1jm8QUguTGV-NX-G87lNXKMSTGQmmDOKT7_ZChYyTubbCTENognL3Ow0M4yPHb_daiYgOzO7hVIe3g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：springboot loggers
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Springboot Loggers is exposed.

## PoC

```yaml
id: springboot-loggers

info:
  name: Springboot Loggers - Exposure
  author: that_juan_,dwisiswant0,wdahlenb,TheZakMan
  severity: low
  description: Springboot Loggers is exposed.
  metadata:
    max-request: 2
    verified: true
  tags: springboot,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/loggers"
      - "{{BaseURL}}/actuator/loggers"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(body, "\"loggers\"")'
          - 'contains_any(tolower(content_type), "application/json", "application/vnd.spring-boot")'
        condition: and

      - type: word
        part: body
        words:
          - '"levels"'
          - '"configuredLevel"'
          - '"effectiveLevel"'
        condition: or
# digest: 4a0a00473045022078e9088fde046fdecfc872985bb5ccd101b42802d0b444ec091fe70f3f6b2a31022100d1b8045371332c573892eb71494033d68bf66cca65fd4fc686c4472fd1137242:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_springboot-loggers-springboot-loggers-exposure.yaml`](../../pocs/2025/2025_springboot-loggers-springboot-loggers-exposure.yaml)


## 参考链接

- https://docs.spring.io/spring-boot/reference/actuator/loggers.html
- https://www.baeldung.com/spring-boot-changing-log-level-at-runtime
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-loggers.yaml
- https://medium.com/@AlexanderObregon/the-mechanics-of-logging-in-spring-boot-7e4b743626fd
- https://last9.io/blog/a-guide-to-spring-boot-logging/
- https://docs.spring.io/spring-boot/api/rest/actuator/loggers.html
- https://ryanharrison.co.uk/2021/01/30/dynamically-change-log-level-runtime-spring-boot.html
