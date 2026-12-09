---
title: 'springboot-httpexchanges: Detects Springboot HTTP Exchanges Actuator'
cve: ''
severity: 低危
type: ''
vendor: ''
product: springboot http exchanges actuator
published: '2026-05-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-httpexchanges.yaml
biupoc_url: https://poc.biu.life/ti/RAhgLnYFMIFJ0uhicTcMXSbG7HmOfp83-Ie6qypDIA-XVGExpvRntboTc0-ADrFHAYiu_sGUo_7VYcJO8-82oijliK6Y3Zh46vPO50Pobg
references:
- https://pentest-tools.com/vulnerabilities-exploits/detects-springboot-http-exchanges-actuator_29276
- https://docs.spring.io/spring-boot/api/rest/actuator/httpexchanges.html
- https://docs.spring.io/spring-boot/reference/actuator/http-exchanges.html
- https://s4e.io/tools/detects-springboot-http-exchanges-actuator-4099
- https://www.baeldung.com/spring-boot-actuator-http
- https://blog.devgenius.io/unlock-the-full-potential-of-spring-boot-actuator-dac2a55c695e
- https://stackoverflow.com/questions/59115578/httptrace-endpoint-of-spring-boot-actuator-doesnt-exist-anymore-with-spring-b
- https://github.com/codecentric/spring-boot-admin/issues/2185
- https://www.appsdeveloperblog.com/how-to-enable-actuators-httptrace-in-spring-boot-3/
- https://master-spring-ter.medium.com/mastering-httpexchange-in-spring-boot-the-future-of-http-communication-b69be1d24602
---

# springboot-httpexchanges: Detects Springboot HTTP Exchanges Actuator

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RAhgLnYFMIFJ0uhicTcMXSbG7HmOfp83-Ie6qypDIA-XVGExpvRntboTc0-ADrFHAYiu_sGUo_7VYcJO8-82oijliK6Y3Zh46vPO50Pobg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：springboot http exchanges actuator
- **收录日期**：2026-05-09
- **PoC 状态**：Public

## 描述

The exposed httpexchanges endpoint can leak recent HTTP request/response data, including URIs, headers, and status codes.

## PoC

```yaml
id: springboot-httpexchanges

info:
  name: Detects Springboot HTTP Exchanges Actuator
  author: parkyoungdu
  severity: low
  description: |
    The exposed httpexchanges endpoint can leak recent HTTP request/response data, including URIs, headers, and status codes.
  reference:
    - https://docs.spring.io/spring-boot/docs/3.0.0/actuator-api/htmlsingle/#httpexchanges
    - https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.0-Migration-Guide
  metadata:
    max-request: 2
  tags: springboot,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/httpexchanges"
      - "{{BaseURL}}/actuator/httpexchanges"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"exchanges"'
          - '"request"'
          - '"response"'
        condition: and

      - type: word
        part: header
        words:
          - "application/json"
          - "application/vnd.spring-boot.actuator"
          - "application/vnd.spring-boot.actuator.v3+json"
        condition: or

      - type: status
        status:
          - 200
# digest: 490a00463044022075340fb3d08872c7a81aa66c71afb9e440a9c2590fe8eeed70f6759c70371ea6022027ecb2ee9c148bd5383c990da7eb86b16f6fb9b1112c9fc3a981b2aac57cca00:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_springboot-httpexchanges-detects-springboot-http-exchanges-actuator.yaml`](../../pocs/2026/2026_springboot-httpexchanges-detects-springboot-http-exchanges-actuator.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-httpexchanges.yaml
- https://pentest-tools.com/vulnerabilities-exploits/detects-springboot-http-exchanges-actuator_29276
- https://docs.spring.io/spring-boot/api/rest/actuator/httpexchanges.html
- https://docs.spring.io/spring-boot/reference/actuator/http-exchanges.html
- https://s4e.io/tools/detects-springboot-http-exchanges-actuator-4099
- https://www.baeldung.com/spring-boot-actuator-http
- https://blog.devgenius.io/unlock-the-full-potential-of-spring-boot-actuator-dac2a55c695e
- https://stackoverflow.com/questions/59115578/httptrace-endpoint-of-spring-boot-actuator-doesnt-exist-anymore-with-spring-b
- https://github.com/codecentric/spring-boot-admin/issues/2185
- https://www.appsdeveloperblog.com/how-to-enable-actuators-httptrace-in-spring-boot-3/
- https://master-spring-ter.medium.com/mastering-httpexchange-in-spring-boot-the-future-of-http-communication-b69be1d24602
