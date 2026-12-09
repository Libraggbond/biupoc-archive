---
title: 'springboot-conditions: Detect Springboot Conditions Actuator'
cve: ''
severity: 低危
type: ''
vendor: ''
product: springboot-conditions
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-conditions.yaml
biupoc_url: https://poc.biu.life/ti/Rd5FkSRGZORiWLJ4gwbcyp69BhYdsKDiWJsqfsGdj5bjgOAAPN51N2yLCwXPjG_jXKdKXbr3eATIU6YwasBEEG0ARdfS
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-conditions.yaml
- https://docs.spring.io/spring-boot/api/rest/actuator/conditions.html
- https://www.baeldung.com/spring-boot-actuators
- https://docs.spring.io/spring-boot/reference/actuator/endpoints.html
- https://github.com/WadQamar10/Templates/blob/main/springboot-conditions.yaml
- https://www.wiz.io/blog/spring-boot-actuator-misconfigurations
---

# springboot-conditions: Detect Springboot Conditions Actuator

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Rd5FkSRGZORiWLJ4gwbcyp69BhYdsKDiWJsqfsGdj5bjgOAAPN51N2yLCwXPjG_jXKdKXbr3eATIU6YwasBEEG0ARdfS) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：springboot-conditions
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Springboot Conditions Actuator is exposed.

## PoC

```yaml
id: springboot-conditions

info:
  name: Detect Springboot Conditions Actuator
  author: DhiyaneshDK
  severity: low
  description: Springboot Conditions Actuator is exposed.
  reference:
    - https://raw.githubusercontent.com/maurosoria/dirsearch/master/db/dicc.txt
  metadata:
    verified: true
    max-request: 2
    shodan-query: title:"Eureka"
  tags: misconfig,springboot,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/conditions"
      - "{{BaseURL}}/actuator/conditions"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"positiveMatches":{'
          - '"unconditionalClasses":['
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
# digest: 4b0a00483046022100a7edf0321d0b5f5a63c7ccb708040501eef5545cd6a09f3d91205e483c4e1c83022100c0d729a7f51fcf282880ad6c7c5098ce8dc40bb0a14bae83f7092bb249b0f163:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_springboot-conditions-detect-springboot-conditions-actuator.yaml`](../../pocs/2025/2025_springboot-conditions-detect-springboot-conditions-actuator.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-conditions.yaml
- https://docs.spring.io/spring-boot/api/rest/actuator/conditions.html
- https://www.baeldung.com/spring-boot-actuators
- https://docs.spring.io/spring-boot/reference/actuator/endpoints.html
- https://github.com/WadQamar10/Templates/blob/main/springboot-conditions.yaml
- https://www.wiz.io/blog/spring-boot-actuator-misconfigurations
