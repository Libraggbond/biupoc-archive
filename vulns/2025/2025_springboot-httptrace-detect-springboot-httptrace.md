---
title: 'springboot-httptrace: Detect Springboot httptrace'
cve: ''
severity: 低危
type: ''
vendor: ''
product: springboot
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-httptrace.yaml
biupoc_url: https://poc.biu.life/ti/7mOFy00vzU1Q39JaEGYbJAREJFJakj5Y6RYGqK7xXP86ljTdVkbuxtfo4QOnuihL2P_NXi_qHzvNEA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-httptrace.yaml
- https://www.baeldung.com/spring-boot-actuator-http
- https://docs.spring.io/spring-boot/docs/2.3.x/api/index.html?org/springframework/boot/actuate/trace/http/HttpTrace.html
- https://stackoverflow.com/questions/59115578/httptrace-endpoint-of-spring-boot-actuator-doesnt-exist-anymore-with-spring-b
- https://vmaks.github.io/2020/10/17/how-to-trace-http-requests-with-spring-boot-actuator/
- https://developer.okta.com/blog/2019/07/17/monitoring-with-actuator
- https://github.com/spring-projects/spring-boot/issues/14966
- https://www.dontpanicblog.co.uk/2017/04/14/spring-boot-actuator-trace/
- https://salithachathuranga94.medium.com/spring-boot-actuator-6f79f93fa1b2
- https://www.masterspringboot.com/spring-boot-actuator/how-to-trace-http-request-and-response-with-spring-boot-actuator/
---

# springboot-httptrace: Detect Springboot httptrace

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7mOFy00vzU1Q39JaEGYbJAREJFJakj5Y6RYGqK7xXP86ljTdVkbuxtfo4QOnuihL2P_NXi_qHzvNEA) ｜ 归档时间：2026-12-09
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
id: springboot-httptrace

info:
  name: Detect Springboot httptrace
  author: that_juan_,dwisiswant0,wdahlenb
  severity: low
  description: View recent HTTP requests and responses
  metadata:
    max-request: 2
  tags: springboot,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/httptrace"
      - "{{BaseURL}}/actuator/httptrace"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"traces"'
          - '"timestamp"'
          - '"principal"'
          - '"session"'
        condition: and

      - type: word
        part: header
        words:
          - "application/json"
          - "application/vnd.spring-boot.actuator"
          - "application/vnd.spring-boot.actuator.v1+json"
        condition: or

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100b26b09960c76bcade01924784ac4508bb23d5c925254a5c64ad17f589350c7ef022100afd64dbacaccc16c2d8de1d6dd998089a1228aea1fdbb3985357d700a4e75517:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_springboot-httptrace-detect-springboot-httptrace.yaml`](../../pocs/2025/2025_springboot-httptrace-detect-springboot-httptrace.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-httptrace.yaml
- https://www.baeldung.com/spring-boot-actuator-http
- https://docs.spring.io/spring-boot/docs/2.3.x/api/index.html?org/springframework/boot/actuate/trace/http/HttpTrace.html
- https://stackoverflow.com/questions/59115578/httptrace-endpoint-of-spring-boot-actuator-doesnt-exist-anymore-with-spring-b
- https://vmaks.github.io/2020/10/17/how-to-trace-http-requests-with-spring-boot-actuator/
- https://developer.okta.com/blog/2019/07/17/monitoring-with-actuator
- https://github.com/spring-projects/spring-boot/issues/14966
- https://www.dontpanicblog.co.uk/2017/04/14/spring-boot-actuator-trace/
- https://salithachathuranga94.medium.com/spring-boot-actuator-6f79f93fa1b2
- https://www.masterspringboot.com/spring-boot-actuator/how-to-trace-http-request-and-response-with-spring-boot-actuator/
