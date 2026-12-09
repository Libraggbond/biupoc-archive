---
title: 'springboot-caches: Springboot Actuator Caches'
cve: ''
severity: 低危
type: ''
vendor: ''
product: springboot-caches
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-caches.yaml
biupoc_url: https://poc.biu.life/ti/TVo192LTzGgMDHy4s-Jx1UzUIxmeLbkEfjrEXkP3SEf2DTwSHYd-0_W4LiEw3SZsQJfJ95MuLPY4QA
references:
- https://docs.spring.io/spring-boot/api/rest/actuator/caches.html
- https://stackoverflow.com/questions/53468702/spring-boot-2-1-cache-actuator-not-present
- https://medium.com/@chinmayabehera_50797/hassle-free-way-of-managing-you-cache-data-in-spring-boot-application-5d5c51ab709c
- https://docs.spring.io/spring-boot/docs/2.1.8.RELEASE/actuator-api/html/
- https://www.baeldung.com/spring-boot-actuators
- https://github.com/spring-projects/spring-boot/issues/30696
- https://medium.com/@iliamsharipov_56660/spring-boot-actuator-for-concurrentmapcache-2c7f0d290934
- https://grafana.com/grafana/dashboards/21303-cache/
- https://www.geeksforgeeks.org/springboot/spring-boot-cache-provider/
- https://github.com/ipalbeniz/spring-boot-caches-endpoint
---

# springboot-caches: Springboot Actuator Caches

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TVo192LTzGgMDHy4s-Jx1UzUIxmeLbkEfjrEXkP3SEf2DTwSHYd-0_W4LiEw3SZsQJfJ95MuLPY4QA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：springboot-caches
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The caches endpoint provides access to the application's caches.

## PoC

```yaml
id: springboot-caches

info:
  name: Springboot Actuator Caches
  author: ELSFA7110
  severity: low
  description: The caches endpoint provides access to the application's caches.
  reference:
    - https://docs.spring.io/spring-boot/docs/current/actuator-api/htmlsingle/#caches
  metadata:
    verified: true
    max-request: 2
  tags: misconfig,springboot,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/caches"
      - "{{BaseURL}}/actuator/caches"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "cacheManagers"

      - type: word
        part: header
        words:
          - "application/json"
          - "application/vnd.spring-boot.actuator"
          - "application/vnd.spring-boot.actuator.v1+json"
          - "application/vnd.spring-boot.actuator.v2+json"
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100fd94564ccaefbfd90b0b23c0582a29b95bd9e8e0f74e52e11db876c1eec05d1f02206ccd1ce6668646be50b6815e730caf0f102ebf3fd636081d603cebcc6af5a385:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_springboot-caches-springboot-actuator-caches.yaml`](../../pocs/2025/2025_springboot-caches-springboot-actuator-caches.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-caches.yaml
- https://docs.spring.io/spring-boot/api/rest/actuator/caches.html
- https://stackoverflow.com/questions/53468702/spring-boot-2-1-cache-actuator-not-present
- https://medium.com/@chinmayabehera_50797/hassle-free-way-of-managing-you-cache-data-in-spring-boot-application-5d5c51ab709c
- https://docs.spring.io/spring-boot/docs/2.1.8.RELEASE/actuator-api/html/
- https://www.baeldung.com/spring-boot-actuators
- https://github.com/spring-projects/spring-boot/issues/30696
- https://medium.com/@iliamsharipov_56660/spring-boot-actuator-for-concurrentmapcache-2c7f0d290934
- https://grafana.com/grafana/dashboards/21303-cache/
- https://www.geeksforgeeks.org/springboot/spring-boot-cache-provider/
- https://github.com/ipalbeniz/spring-boot-caches-endpoint
