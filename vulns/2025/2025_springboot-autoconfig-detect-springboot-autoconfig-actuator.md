---
title: 'springboot-autoconfig: Detect Springboot autoconfig Actuator'
cve: ''
severity: 低危
type: ''
vendor: ''
product: springboot-autoconfig
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-autoconfig.yaml
biupoc_url: https://poc.biu.life/ti/gPNLgkTaMT662bYtgDk5tpfMAX8GwdXnIbjuI-u-VsD-NPllPU4bEP70N_H8SzYB2TUf7hJVVKdWeAz3AX83aG14k8I
references:
- https://www.scribd.com/document/750003702/nykaa
- https://docs.spring.io/spring-boot/reference/using/auto-configuration.html
- https://www.baeldung.com/spring-boot-actuators
- https://docs.spring.io/spring-boot/appendix/auto-configuration-classes/spring-boot-actuator-autoconfigure.html
- https://stackoverflow.com/questions/25989245/how-to-tell-which-spring-boot-autoconfigurers-have-been-activated
- https://mvnrepository.com/artifact/org.springframework.boot/spring-boot-actuator-autoconfigure
- https://www.springboottutorial.com/spring-boot-auto-configuration
- https://howtodoinjava.com/spring-boot/actuator-endpoints-example/
- https://developer.okta.com/blog/2019/07/17/monitoring-with-actuator
- https://docs.spring.io/spring-boot/docs/2.5.0/reference/html/actuator.html
---

# springboot-autoconfig: Detect Springboot autoconfig Actuator

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gPNLgkTaMT662bYtgDk5tpfMAX8GwdXnIbjuI-u-VsD-NPllPU4bEP70N_H8SzYB2TUf7hJVVKdWeAz3AX83aG14k8I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：springboot-autoconfig
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Displays an auto-configuration report showing all auto-configuration candidates and the reason why they 'were' or 'were not' applied.

## PoC

```yaml
id: springboot-autoconfig

info:
  name: Detect Springboot autoconfig Actuator
  author: pussycat0x
  severity: low
  description: Displays an auto-configuration report showing all auto-configuration candidates and the reason why they 'were' or 'were not' applied.
  metadata:
    max-request: 2
  tags: springboot,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/autoconfig"
      - "{{BaseURL}}/actuator/autoconfig"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "positiveMatches"
          - "AuditAutoConfiguration#auditListener"
          - "EndpointAutoConfiguration#beansEndpoint"
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100dc871c8d12b26fd89a76b33b09f16f0cd5e7c60c0328687df0a329a9c4ccb1ec0221009485bd7673bf7a291fcceda39ceb792baeb88e12e48600b811b71b2c914286aa:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_springboot-autoconfig-detect-springboot-autoconfig-actuator.yaml`](../../pocs/2025/2025_springboot-autoconfig-detect-springboot-autoconfig-actuator.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-autoconfig.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://docs.spring.io/spring-boot/reference/using/auto-configuration.html
- https://www.baeldung.com/spring-boot-actuators
- https://docs.spring.io/spring-boot/appendix/auto-configuration-classes/spring-boot-actuator-autoconfigure.html
- https://stackoverflow.com/questions/25989245/how-to-tell-which-spring-boot-autoconfigurers-have-been-activated
- https://mvnrepository.com/artifact/org.springframework.boot/spring-boot-actuator-autoconfigure
- https://www.springboottutorial.com/spring-boot-auto-configuration
- https://howtodoinjava.com/spring-boot/actuator-endpoints-example/
- https://developer.okta.com/blog/2019/07/17/monitoring-with-actuator
- https://docs.spring.io/spring-boot/docs/2.5.0/reference/html/actuator.html
