---
title: 'springboot-mappings: Detect Springboot Mappings Actuator'
cve: ''
severity: 低危
type: ''
vendor: ''
product: springboot
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-mappings.yaml
biupoc_url: https://poc.biu.life/ti/oCFnKx56L6o1lANNMYssFH1HZDwEl-dd4gj8Wn8ROkipo3C3ZBGK9AOAv1Dp2zbNI7qLBJuXWiD11CSUMeSBZpAU
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-mappings.yaml
- https://docs.spring.io/spring-boot/api/rest/actuator/mappings.html
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://www.baeldung.com/spring-boot-actuators
- https://docs.spring.io/spring-boot/reference/actuator/endpoints.html
- https://stackoverflow.com/questions/54767176/springboot-show-registered-mappings
- https://www.wiz.io/blog/spring-boot-actuator-misconfigurations
---

# springboot-mappings: Detect Springboot Mappings Actuator

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oCFnKx56L6o1lANNMYssFH1HZDwEl-dd4gj8Wn8ROkipo3C3ZBGK9AOAv1Dp2zbNI7qLBJuXWiD11CSUMeSBZpAU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：springboot
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Additional routes may be displayed

## PoC

```yaml
id: springboot-mappings

info:
  name: Detect Springboot Mappings Actuator
  author: that_juan_,dwisiswant0,wdahlenb
  severity: low
  description: Additional routes may be displayed
  metadata:
    max-request: 2
  tags: springboot,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/mappings"
      - "{{BaseURL}}/actuator/mappings"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "mappings"
          - "method"
          - "produces"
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
# digest: 490a00463044022035148ef4e912d907edfe4548e34460331c55eeaf19e2f7530856ec174b01d8d402203a46499700210625862e1421fac34228bb47f629ead62ccb227629d387f10a3c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_springboot-mappings-detect-springboot-mappings-actuator.yaml`](../../pocs/2025/2025_springboot-mappings-detect-springboot-mappings-actuator.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-mappings.yaml
- https://docs.spring.io/spring-boot/api/rest/actuator/mappings.html
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://www.baeldung.com/spring-boot-actuators
- https://docs.spring.io/spring-boot/reference/actuator/endpoints.html
- https://stackoverflow.com/questions/54767176/springboot-show-registered-mappings
- https://www.wiz.io/blog/spring-boot-actuator-misconfigurations
