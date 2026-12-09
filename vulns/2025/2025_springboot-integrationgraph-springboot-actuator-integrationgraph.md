---
title: 'springboot-integrationgraph: Springboot Actuator integrationgraph'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Springboot Actuator
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-integrationgraph.yaml
biupoc_url: https://poc.biu.life/ti/Bz9zUWRSfTiRqY77mPqvtcQx0IRlbKi7RK8rp4nwVh8pXPrkIpdwGJ3oYQoOVRNyk1lZ1dyz6hUqtgLLEf46E4fm
references:
- https://docs.spring.io/spring-boot/api/rest/actuator/integrationgraph.html
- https://docs.spring.io/spring-boot/reference/actuator/index.html
- https://springframework.guru/actuator-in-spring-boot/
- https://blog.stackademic.com/spring-boot-actuator-the-next-level-secrets-they-dont-talk-about-a1e948592fe3
- https://spring-doc.cn/spring-boot/3.4.0-M3/api_rest_actuator_integrationgraph.en.html
- https://github.com/spring-projects/spring-integration/issues/9335
- https://doc.spring4all.com/spring-boot/3.4.6/api/rest/actuator/integrationgraph.html
- https://toparvion.pro/en/post/2020/integraph/
- https://docs.spring.io/spring-boot/docs/2.5.0/reference/html/actuator.html
- https://docs.spring.io/spring-integration/reference/graph.html
- https://docs.spring.io/spring-integration/reference/integration-graph-controller.html
- https://doc.spring4all.com/spring-boot/3.5.0/api/rest/actuator/integrationgraph.html
- https://www.baeldung.com/spring-boot-actuators
- https://stackoverflow.com/questions/34023477/spring-integration-spring-boot-actuator-endpoints-not-showing-up
---

# springboot-integrationgraph: Springboot Actuator integrationgraph

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Bz9zUWRSfTiRqY77mPqvtcQx0IRlbKi7RK8rp4nwVh8pXPrkIpdwGJ3oYQoOVRNyk1lZ1dyz6hUqtgLLEf46E4fm) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Springboot Actuator
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The integrationgraph endpoint exposes a graph containing all Spring Integration components.

## PoC

```yaml
id: springboot-integrationgraph

info:
  name: Springboot Actuator integrationgraph
  author: ELSFA7110
  severity: low
  description: |
    The integrationgraph endpoint exposes a graph containing all Spring Integration components.
  reference:
    - https://docs.spring.io/spring-boot/docs/current/actuator-api/htmlsingle/
  metadata:
    verified: true
    max-request: 2
  tags: misconfig,springboot,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/integrationgraph"
      - "{{BaseURL}}/actuator/integrationgraph"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "provider"
          - "integrationPatternType"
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
# digest: 480a00453043021f089f63db6c063ceec452ba54d488328781d71260c87133a8d3f92fce33ed6a022031fb3e86c3046b6cba53144c98967e104c12cadeb9192c43d7f6002fbbdb1af3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_springboot-integrationgraph-springboot-actuator-integrationgraph.yaml`](../../pocs/2025/2025_springboot-integrationgraph-springboot-actuator-integrationgraph.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-integrationgraph.yaml
- https://docs.spring.io/spring-boot/api/rest/actuator/integrationgraph.html
- https://docs.spring.io/spring-boot/reference/actuator/index.html
- https://springframework.guru/actuator-in-spring-boot/
- https://blog.stackademic.com/spring-boot-actuator-the-next-level-secrets-they-dont-talk-about-a1e948592fe3
- https://spring-doc.cn/spring-boot/3.4.0-M3/api_rest_actuator_integrationgraph.en.html
- https://github.com/spring-projects/spring-integration/issues/9335
- https://doc.spring4all.com/spring-boot/3.4.6/api/rest/actuator/integrationgraph.html
- https://toparvion.pro/en/post/2020/integraph/
- https://docs.spring.io/spring-boot/docs/2.5.0/reference/html/actuator.html
- https://docs.spring.io/spring-integration/reference/graph.html
- https://docs.spring.io/spring-integration/reference/integration-graph-controller.html
- https://doc.spring4all.com/spring-boot/3.5.0/api/rest/actuator/integrationgraph.html
- https://www.baeldung.com/spring-boot-actuators
- https://stackoverflow.com/questions/34023477/spring-integration-spring-boot-actuator-endpoints-not-showing-up
