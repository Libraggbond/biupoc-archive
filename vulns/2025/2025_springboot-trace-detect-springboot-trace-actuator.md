---
title: 'springboot-trace: Detect Springboot Trace Actuator'
cve: ''
severity: 低危
type: ''
vendor: ''
product: springboot
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-trace.yaml
biupoc_url: https://poc.biu.life/ti/5vuZM9m_tq3Ac7XkS6UlEMYYP5g-IpQ_Of0kQqKU-w4pGIbt-T6tywjCBAkde_Z79w9NshjgQgFQg0U3FjAy2Q
references:
- https://docs.spring.io/spring-boot/reference/actuator/tracing.html
- https://www.baeldung.com/spring-boot-actuator-http
- https://stackoverflow.com/questions/75256503/spring-actuator-to-expose-trace-or-tracing-endpoint-for-traceid-spanid-and-par
- https://oneuptime.com/blog/post/2026-02-01-spring-boot-distributed-tracing/view
- https://last9.io/blog/distributed-tracing-with-spring-boot/
- https://www.dontpanicblog.co.uk/2017/04/14/spring-boot-actuator-trace/
- https://github.com/micrometer-metrics/tracing
- https://github.com/spring-cloud/spring-cloud-sleuth
- https://www.baeldung.com/spring-boot-actuators
- https://www.callicoder.com/spring-boot-actuator/
---

# springboot-trace: Detect Springboot Trace Actuator

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5vuZM9m_tq3Ac7XkS6UlEMYYP5g-IpQ_Of0kQqKU-w4pGIbt-T6tywjCBAkde_Z79w9NshjgQgFQg0U3FjAy2Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：springboot
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

View recent HTTP requests and responses

## PoC

```yaml
id: springboot-trace

info:
  name: Detect Springboot Trace Actuator
  author: that_juan_,dwisiswant0,wdahlenb
  severity: low
  description: View recent HTTP requests and responses
  metadata:
    max-request: 1
  tags: misconfig,springboot,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/trace"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"timestamp"'
          - '"info"'
          - '"method"'
          - '"path"'
        condition: and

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
# digest: 490a00463044022047274e84b12eb16842a30e373cad309cc5c35e6d0d78172bafffc96884a52c2902203c7a17982437278ad2033aa1c0f2dec25a6f1971a92a3e32607b0e3d0f4f2780:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_springboot-trace-detect-springboot-trace-actuator.yaml`](../../pocs/2025/2025_springboot-trace-detect-springboot-trace-actuator.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-trace.yaml
- https://docs.spring.io/spring-boot/reference/actuator/tracing.html
- https://www.baeldung.com/spring-boot-actuator-http
- https://stackoverflow.com/questions/75256503/spring-actuator-to-expose-trace-or-tracing-endpoint-for-traceid-spanid-and-par
- https://oneuptime.com/blog/post/2026-02-01-spring-boot-distributed-tracing/view
- https://last9.io/blog/distributed-tracing-with-spring-boot/
- https://www.dontpanicblog.co.uk/2017/04/14/spring-boot-actuator-trace/
- https://github.com/micrometer-metrics/tracing
- https://github.com/spring-cloud/spring-cloud-sleuth
- https://www.baeldung.com/spring-boot-actuators
- https://www.callicoder.com/spring-boot-actuator/
