---
title: 'springboot-metrics: Springboot Actuator Metrics - Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: springboot metrics
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-metrics.yaml
biupoc_url: https://poc.biu.life/ti/DI1c9qALuFj5DoaxZjdsZDhMqy1Lqir6r3R-FeEPiTV8W-1hWHmKRmxZ3BU3Ia7l5XGmjXwHmQikgBbZnDeTvpSS-DKECg
references:
- https://docs.spring.io/spring-boot/reference/actuator/metrics.html
- https://medium.com/@AlexanderObregon/the-mechanics-behind-spring-boot-actuator-metrics-configuration-a91ce587f2ea
- https://blog.ycrash.io/exposing-jvm-metrics-over-actuator-in-spring-boot-4/
- https://www.baeldung.com/spring-boot-actuators
- https://blog.stackademic.com/monitoring-spring-boot-applications-using-actuator-metrics-4e5db6fa2d4f
- https://faun.pub/java-23-springboot-3-3-4-metrics-micrometer-prometheus-actuator-part-5-f67f0581815c
- https://stackoverflow.com/questions/48503571/spring-boot-2-actuator-metrics-endpoint-not-working
- https://www.geeksforgeeks.org/java/spring-boot-actuator/
- https://dev.to/devcorner/spring-boot-actuator-and-micrometer-monitoring-made-easy-430h
- https://uptrace.dev/blog/spring-boot-microservices-monitoring
- https://www.callicoder.com/spring-boot-actuator-metrics-monitoring-dashboard-prometheus-grafana/
- https://ryanharrison.co.uk/2021/01/06/gathering-metrics-micrometer-spring-boot-actuator.html
---

# springboot-metrics: Springboot Actuator Metrics - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DI1c9qALuFj5DoaxZjdsZDhMqy1Lqir6r3R-FeEPiTV8W-1hWHmKRmxZ3BU3Ia7l5XGmjXwHmQikgBbZnDeTvpSS-DKECg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：springboot metrics
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Spring Boot Metrics Actuator endpoint was detected, which may expose system metrics information. This template detects both older Spring Boot 1.x format and newer 2.x/3.x format.

## PoC

```yaml
id: springboot-metrics

info:
  name: Springboot Actuator Metrics - Exposure
  author: pussycat0x,TheZakMan
  severity: low
  description: |
    Spring Boot Metrics Actuator endpoint was detected, which may expose system metrics information. This template detects both older Spring Boot 1.x format and newer 2.x/3.x format.
  metadata:
    verified: true
    max-request: 2
  tags: springboot,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/metrics"
      - "{{BaseURL}}/actuator/metrics"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - "contains_any(tolower(content_type), 'application/json', 'application/vnd.spring-boot')"
          - "status_code == 200"
        condition: and

      - type: word
        part: body
        words:
          - '{"mem":'
          - '{"heap":'
          - '{"nonheap":'
          - '{"threads":'
          - '{"gc":'
          - '{"names":['
          - '"jvm.memory'
          - '"process.cpu'
        condition: or
# digest: 4b0a00483046022100acefa4eb0e3499e4349c533ff17d228678a63f70d02c1ede45add55c52dfc68c022100dcdf4f72a00cdeaa8801daf8f9e76e472b832ff3116dcf7283aa10cadf4bfea5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_springboot-metrics-springboot-actuator-metrics-exposure.yaml`](../../pocs/2025/2025_springboot-metrics-springboot-actuator-metrics-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-metrics.yaml
- https://docs.spring.io/spring-boot/reference/actuator/metrics.html
- https://medium.com/@AlexanderObregon/the-mechanics-behind-spring-boot-actuator-metrics-configuration-a91ce587f2ea
- https://blog.ycrash.io/exposing-jvm-metrics-over-actuator-in-spring-boot-4/
- https://www.baeldung.com/spring-boot-actuators
- https://blog.stackademic.com/monitoring-spring-boot-applications-using-actuator-metrics-4e5db6fa2d4f
- https://faun.pub/java-23-springboot-3-3-4-metrics-micrometer-prometheus-actuator-part-5-f67f0581815c
- https://stackoverflow.com/questions/48503571/spring-boot-2-actuator-metrics-endpoint-not-working
- https://www.geeksforgeeks.org/java/spring-boot-actuator/
- https://dev.to/devcorner/spring-boot-actuator-and-micrometer-monitoring-made-easy-430h
- https://uptrace.dev/blog/spring-boot-microservices-monitoring
- https://www.callicoder.com/spring-boot-actuator-metrics-monitoring-dashboard-prometheus-grafana/
- https://ryanharrison.co.uk/2021/01/06/gathering-metrics-micrometer-spring-boot-actuator.html
