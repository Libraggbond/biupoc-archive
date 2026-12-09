---
title: 'springboot-jolokia: Detects Springboot Jolokia Actuator'
cve: ''
severity: 低危
type: ''
vendor: ''
product: springboot jolokia
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-jolokia.yaml
biupoc_url: https://poc.biu.life/ti/xeG6VIimoPmQggTI3D1JiwDX8R079v6_cpB9g5zjX2pQNjoLcjifsR4SOTmp2koG34xNrPz9PPh03zQEg6VFv33bXQ
references:
- https://jolokia.org/reference/html/manual/spring.html
- https://www.baeldung.com/jolokia-spring-boot-integration
- https://stackoverflow.com/questions/77343128/can-someone-give-me-a-reference-to-enable-actuator-jolokia-on-a-spring-boot-app
- https://github.com/spring-projects/spring-boot/issues/17647
- https://jolokia.org/
- https://github.com/mpgn/Spring-Boot-Actuator-Exploit
- https://docs.spring.io/spring-boot/docs/2.2.0.RELEASE/reference/html/production-ready-features.html
- https://beaglesecurity.com/blog/vulnerability/spring-boot-actuators-xxe.html
- https://s4e.io/tools/springboot-jolokia-actuator-exposure-scanner
- https://www.wiz.io/blog/spring-boot-actuator-misconfigurations
---

# springboot-jolokia: Detects Springboot Jolokia Actuator

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xeG6VIimoPmQggTI3D1JiwDX8R079v6_cpB9g5zjX2pQNjoLcjifsR4SOTmp2koG34xNrPz9PPh03zQEg6VFv33bXQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：springboot jolokia
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Springboot Jolokia Actuator is exposed.

## PoC

```yaml
id: springboot-jolokia

info:
  name: Detects Springboot Jolokia Actuator
  author: DhiyaneshDK
  severity: low
  description: Springboot Jolokia Actuator is exposed.
  reference:
    - https://raw.githubusercontent.com/maurosoria/dirsearch/master/db/dicc.txt
  metadata:
    verified: true
    max-request: 2
    shodan-query: title:"Eureka"
  tags: misconfig,springboot,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/jolokia"
      - "{{BaseURL}}/actuator/jolokia"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"config":{'
          - '"agentId":"'
        condition: and

      - type: word
        part: header
        words:
          - "application/json"
          - "application/vnd.spring-boot.actuator"
          - "application/vnd.spring-boot.actuator.v1+json"
          - "application/vnd.spring-boot.actuator.v2+json"
          - "application/vnd.spring-boot.actuator.v3+json"
          - "text/plain"
        condition: or

      - type: status
        status:
          - 200
# digest: 490a0046304402202f947c88823cb5ec0b0e326936467ac0525bee5ec61e9ba1a21a5a8d018a61a80220741fcebde48c28ee20fd31bbabd5574e2f44413da1214b02fcb57bd8b1a1ce4c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_springboot-jolokia-detects-springboot-jolokia-actuator.yaml`](../../pocs/2025/2025_springboot-jolokia-detects-springboot-jolokia-actuator.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-jolokia.yaml
- https://jolokia.org/reference/html/manual/spring.html
- https://www.baeldung.com/jolokia-spring-boot-integration
- https://stackoverflow.com/questions/77343128/can-someone-give-me-a-reference-to-enable-actuator-jolokia-on-a-spring-boot-app
- https://github.com/spring-projects/spring-boot/issues/17647
- https://jolokia.org/
- https://github.com/mpgn/Spring-Boot-Actuator-Exploit
- https://docs.spring.io/spring-boot/docs/2.2.0.RELEASE/reference/html/production-ready-features.html
- https://beaglesecurity.com/blog/vulnerability/spring-boot-actuators-xxe.html
- https://s4e.io/tools/springboot-jolokia-actuator-exposure-scanner
- https://www.wiz.io/blog/spring-boot-actuator-misconfigurations
