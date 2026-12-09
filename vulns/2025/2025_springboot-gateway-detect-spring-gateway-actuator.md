---
title: 'springboot-gateway: Detect Spring Gateway Actuator'
cve: ''
severity: 中危
type: ''
vendor: spring
product: springboot-gateway
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-gateway.yaml
biupoc_url: https://poc.biu.life/ti/fvRpqb9ww0DvMH-ftZ8O3eeu5afWuB_GJdVlyNwwMmimgH4xNpaZ4U7V51x14KrKSt3UC6Qoch4Vo1p3zXUGP6ag
references:
- https://docs.spring.io/spring-cloud-gateway/reference/spring-cloud-gateway-server-webflux/actuator-api.html
- https://www.wiz.io/blog/spring-boot-actuator-misconfigurations
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-gateway.yaml
- https://wya.pl/2021/12/20/bring-your-own-ssrf-the-gateway-actuator/
- https://cloud.spring.io/spring-cloud-gateway/multi/multi__actuator_api.html
- https://techdocs.broadcom.com/us/en/vmware-tanzu/spring/spring-cloud-gateway-for-kubernetes/2-2/scg-k8s/guides-actuator-endpoint.html
- https://www.baeldung.com/spring-boot-actuators
- https://github.com/spring-cloud/spring-cloud-gateway/issues/3233
- https://nsfocusglobal.com/spring-cloud-gateway-remote-code-execution-vulnerability-cve-2022-22947-alert/
---

# springboot-gateway: Detect Spring Gateway Actuator

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fvRpqb9ww0DvMH-ftZ8O3eeu5afWuB_GJdVlyNwwMmimgH4xNpaZ4U7V51x14KrKSt3UC6Qoch4Vo1p3zXUGP6ag) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：springboot-gateway
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Sensitive environment variables may not be masked

## PoC

```yaml
id: springboot-gateway

info:
  name: Detect Spring Gateway Actuator
  author: wdahlenb
  severity: medium
  description: Sensitive environment variables may not be masked
  reference:
    - https://wya.pl/2021/12/20/bring-your-own-ssrf-the-gateway-actuator/
  metadata:
    max-request: 2
  tags: springboot,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/gateway/routes"
      - "{{BaseURL}}/actuator/gateway/routes"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "predicate"
          - "route_id"
        condition: and

      - type: word
        part: header
        words:
          - "application/json"

      - type: status
        status:
          - 200
# digest: 490a00463044022062e8a19a805cc58f9b4008d858eefc6113ef082405b3a867efebe258ebb6a18b022059a56075ee6276a1271b470266bfa836ad6161daa0d33a798799451a388229c1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_springboot-gateway-detect-spring-gateway-actuator.yaml`](../../pocs/2025/2025_springboot-gateway-detect-spring-gateway-actuator.yaml)


## 参考链接

- https://docs.spring.io/spring-cloud-gateway/reference/spring-cloud-gateway-server-webflux/actuator-api.html
- https://www.wiz.io/blog/spring-boot-actuator-misconfigurations
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-gateway.yaml
- https://wya.pl/2021/12/20/bring-your-own-ssrf-the-gateway-actuator/
- https://cloud.spring.io/spring-cloud-gateway/multi/multi__actuator_api.html
- https://techdocs.broadcom.com/us/en/vmware-tanzu/spring/spring-cloud-gateway-for-kubernetes/2-2/scg-k8s/guides-actuator-endpoint.html
- https://www.baeldung.com/spring-boot-actuators
- https://github.com/spring-cloud/spring-cloud-gateway/issues/3233
- https://nsfocusglobal.com/spring-cloud-gateway-remote-code-execution-vulnerability-cve-2022-22947-alert/
