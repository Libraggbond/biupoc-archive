---
title: 'springboot-logfile: Detects Springboot Logfile Actuator'
cve: ''
severity: 低危
type: ''
vendor: vmware
product: Spring Boot
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-logfile.yaml
biupoc_url: https://poc.biu.life/ti/ucvNjPnSDjwixdy5wTqg8zdmotVa-BNEujfWJAWBfzXdMCee-5Cp3Oq_sugwU0s7SXaDJiSud3S0QuaUX_PmHqKq1g
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-logfile.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://docs.spring.io/spring-boot/api/rest/actuator/logfile.html
- https://medium.com/@reetesh043/accessing-application-log-in-spring-boot-using-actuator-logfile-endpoint-d252a68ac6b8
- https://github.com/lukashinsch/spring-boot-actuator-logview
- https://stackoverflow.com/questions/56712288/spring-boot-actuator-logfile-link-is-not-working-after-providing-custom-logback
- https://docs.spring.io/spring-boot/docs/2.4.x/reference/html/production-ready-features.html
---

# springboot-logfile: Detects Springboot Logfile Actuator

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ucvNjPnSDjwixdy5wTqg8zdmotVa-BNEujfWJAWBfzXdMCee-5Cp3Oq_sugwU0s7SXaDJiSud3S0QuaUX_PmHqKq1g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Spring Boot
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Springboot Logfile Actuator is exposed.

## PoC

```yaml
id: springboot-logfile

info:
  name: Detects Springboot Logfile Actuator
  author: DhiyaneshDK
  severity: low
  description: Springboot Logfile Actuator is exposed.
  reference:
    - https://raw.githubusercontent.com/maurosoria/dirsearch/master/db/dicc.txt
  metadata:
    verified: true
    max-request: 3
    shodan-query: title:"Eureka"
  tags: misconfig,springboot,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/logfile"
      - "{{BaseURL}}/actuator/logfile"
      - "{{BaseURL}}/actuators/logfile"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'springframework.web.HttpRequestMethodNotSupportedException'
          - 'INFO'
        condition: and

      - type: word
        part: header
        words:
          - "text/plain"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100acaa2dceefa3cdf2ae95fc7607bf778f04d1ca3f9cda49780d1242417e298b7b02201e1684144f1ee28537e352d2fe9f8b917e7d63992e2b4d34bd45fe67ffeb78a1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_springboot-logfile-detects-springboot-logfile-actuator.yaml`](../../pocs/2025/2025_springboot-logfile-detects-springboot-logfile-actuator.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-logfile.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://docs.spring.io/spring-boot/api/rest/actuator/logfile.html
- https://medium.com/@reetesh043/accessing-application-log-in-spring-boot-using-actuator-logfile-endpoint-d252a68ac6b8
- https://github.com/lukashinsch/spring-boot-actuator-logview
- https://stackoverflow.com/questions/56712288/spring-boot-actuator-logfile-link-is-not-working-after-providing-custom-logback
- https://docs.spring.io/spring-boot/docs/2.4.x/reference/html/production-ready-features.html
