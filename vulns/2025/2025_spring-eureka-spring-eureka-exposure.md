---
title: 'spring-eureka: Spring Eureka Exposure'
cve: ''
severity: 低危
type: ''
vendor: spring
product: springeureka
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/spring-eureka.yaml
biupoc_url: https://poc.biu.life/ti/5v7NRI1VgrZAJiYMJsFOz4W_0i9gEAB7pw4er-tgxTYwsBIplW8aOHyh93VAgaFHW9Aix2c
references:
- https://s4e.io/tools/spring-eureka-exposure-scanner
- https://engineering.backbase.com/2023/05/16/hacking-netflix-eureka/
- https://0xdf.gitlab.io/2025/08/30/htb-eureka.html
- https://hacktricks.wiki/en/network-services-pentesting/pentesting-web/spring-actuators.html
- https://www.tenable.com/plugins/was/114525
- https://cloud.spring.io/spring-cloud-netflix/multi/multi__service_discovery_eureka_clients.html
- https://medium.com/@dinesharney/building-a-spring-api-gateway-with-eureka-for-microservices-695ed220d73b
---

# spring-eureka: Spring Eureka Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5v7NRI1VgrZAJiYMJsFOz4W_0i9gEAB7pw4er-tgxTYwsBIplW8aOHyh93VAgaFHW9Aix2c) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：springeureka
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Spring Eureka is exposed.

## PoC

```yaml
id: spring-eureka

info:
  name: Spring Eureka Exposure
  author: tess
  severity: low
  description: Spring Eureka is exposed.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Eureka"
  tags: misconfig,springboot,exposure,eureka,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Eureka'
          - 'Toggle navigation'
          - 'Last 1000 since startup'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100860d0363f66f7f57922fa221c01fef823f56871a7a5cc6865784c37128d28cb70220079c3ce112d2868efa4087f16d3d7d5fb42acc1053b9292f55c5ada5d368fe76:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_spring-eureka-spring-eureka-exposure.yaml`](../../pocs/2025/2025_spring-eureka-spring-eureka-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/spring-eureka.yaml
- https://s4e.io/tools/spring-eureka-exposure-scanner
- https://engineering.backbase.com/2023/05/16/hacking-netflix-eureka/
- https://0xdf.gitlab.io/2025/08/30/htb-eureka.html
- https://hacktricks.wiki/en/network-services-pentesting/pentesting-web/spring-actuators.html
- https://www.tenable.com/plugins/was/114525
- https://cloud.spring.io/spring-cloud-netflix/multi/multi__service_discovery_eureka_clients.html
- https://medium.com/@dinesharney/building-a-spring-api-gateway-with-eureka-for-microservices-695ed220d73b
