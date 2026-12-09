---
title: 'springboot-configprops: Detect Springboot Configprops Actuator'
cve: ''
severity: 低危
type: ''
vendor: ''
product: springboot configprops
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-configprops.yaml
biupoc_url: https://poc.biu.life/ti/UoBaRce_OdVUeEaYlNRzhm7F7JkQGfVPxOw5qEW58PxPrMLIEhXCCUCp_odn9rJ2XHoJEnfX5Yncj64-DhE60nvKAW4tbw
references:
- https://docs.spring.io/spring-boot/api/rest/actuator/configprops.html
- https://docs.spring.io/spring-boot/reference/actuator/endpoints.html
- https://www.baeldung.com/spring-boot-actuators
- https://github.com/qxo/springboot-actuator-configprops-npe-poc
- https://stackoverflow.com/questions/28300232/spring-boot-actuator-hides-property-values-in-env-endpoint
- https://www.innoq.com/en/articles/2025/04/spring-boot-actuator-endpoints/
- https://github.com/spring-projects/spring-boot/issues/13878
- https://0xn3va.gitbook.io/cheat-sheets/framework/spring/spring-boot-actuators
- https://www.wiz.io/blog/spring-boot-actuator-misconfigurations
- https://howtodoinjava.com/spring-boot/actuator-endpoints-example/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-configprops.yaml
---

# springboot-configprops: Detect Springboot Configprops Actuator

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UoBaRce_OdVUeEaYlNRzhm7F7JkQGfVPxOw5qEW58PxPrMLIEhXCCUCp_odn9rJ2XHoJEnfX5Yncj64-DhE60nvKAW4tbw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：springboot configprops
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Sensitive environment variables may not be masked

## PoC

```yaml
id: springboot-configprops

info:
  name: Detect Springboot Configprops Actuator
  author: that_juan_,dwisiswant0,wdahlenb
  severity: low
  description: Sensitive environment variables may not be masked
  metadata:
    max-request: 2
  tags: springboot,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/configprops"
      - "{{BaseURL}}/actuator/configprops"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "org.springframework.boot.actuate"
          - "beans"
          - "context"
        condition: and

      - type: status
        status:
          - 200

      - type: word
        words:
          - "application/json"
          - "application/vnd.spring-boot.actuator"
          - "application/vnd.spring-boot.actuator.v1+json"
        condition: or
        part: header
# digest: 490a00463044022058b014d78339f9d33e82ca6554f49780455ac5ae31f9aa6189dfd521494a674102206df0005f2c4c4d738e54d53de75b4ce41ddf6964686a7940c9336195bf1e97c1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_springboot-configprops-detect-springboot-configprops-actuator.yaml`](../../pocs/2025/2025_springboot-configprops-detect-springboot-configprops-actuator.yaml)


## 参考链接

- https://docs.spring.io/spring-boot/api/rest/actuator/configprops.html
- https://docs.spring.io/spring-boot/reference/actuator/endpoints.html
- https://www.baeldung.com/spring-boot-actuators
- https://github.com/qxo/springboot-actuator-configprops-npe-poc
- https://stackoverflow.com/questions/28300232/spring-boot-actuator-hides-property-values-in-env-endpoint
- https://www.innoq.com/en/articles/2025/04/spring-boot-actuator-endpoints/
- https://github.com/spring-projects/spring-boot/issues/13878
- https://0xn3va.gitbook.io/cheat-sheets/framework/spring/spring-boot-actuators
- https://www.wiz.io/blog/spring-boot-actuator-misconfigurations
- https://howtodoinjava.com/spring-boot/actuator-endpoints-example/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-configprops.yaml
