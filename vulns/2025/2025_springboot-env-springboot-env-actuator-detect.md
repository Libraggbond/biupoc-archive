---
title: 'springboot-env: Springboot Env Actuator - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: springboot env
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-env.yaml
biupoc_url: https://poc.biu.life/ti/Mp1d744RIvCK7LGBpa1jslBaWREgmz54isQzIl_S5sPxxjHdYpK0-eidBVWNFL9KNkcxb-wMUDPPgfiXiJ0bHA
references:
- https://beaglesecurity.com/blog/vulnerability/detect-springboot-env-actuator.html
- https://www.wiz.io/blog/spring-boot-actuator-misconfigurations
- https://docs.spring.io/spring-boot/api/rest/actuator/env.html
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/spring-boot-actuator-endpoint-detected
- https://docs.escape.tech/documentation/reference/vulnerabilities/springboot_actuator_env/
- https://docs.spring.io/spring-boot/reference/actuator/endpoints.html
- https://github.com/projectdiscovery/nuclei-templates/issues/7983
- https://s4e.io/tools/hikvision-springboot-env-actuator-configuration-disclosure-scanner
- https://stackoverflow.com/questions/28300232/spring-boot-actuator-hides-property-values-in-env-endpoint
- https://www.baeldung.com/spring-boot-actuators
---

# springboot-env: Springboot Env Actuator - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Mp1d744RIvCK7LGBpa1jslBaWREgmz54isQzIl_S5sPxxjHdYpK0-eidBVWNFL9KNkcxb-wMUDPPgfiXiJ0bHA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：springboot env
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Sensitive environment variables may not be masked

## PoC

```yaml
id: springboot-env

info:
  name: Springboot Env Actuator - Detect
  author: that_juan_,dwisiswant0,wdahlenb,philippedelteil,stupidfish
  severity: low
  description: Sensitive environment variables may not be masked
  metadata:
    max-request: 4
  tags: misconfig,springboot,env,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/env"
      - "{{BaseURL}}/actuator/env"
      - "{{BaseURL}}/actuator;/env;"
      - "{{BaseURL}}/message-api/actuator/env"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "applicationConfig"
          - "activeProfiles"
        condition: or

      - type: word
        part: body
        words:
          - "server.port"
          - "local.server.port"
        condition: or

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
# digest: 4a0a00473045022056e57840cc56ae6782bc4fe95e62a3eb07b341bfc1d8a7b34d903a1bdef414f4022100d1f375e4dca5395b85369e3e4737ed19d4b80ddbbcea8be8b80e7b2373e85ba0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_springboot-env-springboot-env-actuator-detect.yaml`](../../pocs/2025/2025_springboot-env-springboot-env-actuator-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-env.yaml
- https://beaglesecurity.com/blog/vulnerability/detect-springboot-env-actuator.html
- https://www.wiz.io/blog/spring-boot-actuator-misconfigurations
- https://docs.spring.io/spring-boot/api/rest/actuator/env.html
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/spring-boot-actuator-endpoint-detected
- https://docs.escape.tech/documentation/reference/vulnerabilities/springboot_actuator_env/
- https://docs.spring.io/spring-boot/reference/actuator/endpoints.html
- https://github.com/projectdiscovery/nuclei-templates/issues/7983
- https://s4e.io/tools/hikvision-springboot-env-actuator-configuration-disclosure-scanner
- https://stackoverflow.com/questions/28300232/spring-boot-actuator-hides-property-values-in-env-endpoint
- https://www.baeldung.com/spring-boot-actuators
