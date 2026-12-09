---
title: 'springboot-beans: Detect Springboot Beans Actuator'
cve: ''
severity: 低危
type: ''
vendor: ''
product: springboot beans
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-beans.yaml
biupoc_url: https://poc.biu.life/ti/IXIrDk66NZvoQmk9Xey_1xoF0Nowqxe5MAPLe7cQ_oLckFdBXqnIt9ENi0DWZk753vduPj8gc2y2ZMZY1O8C7Q
references:
- https://docs.spring.io/spring-boot/api/rest/actuator/beans.html
- https://stackoverflow.com/questions/49174700/spring-boot-2-actuator-endpoint-where-is-beans-endpoint
- https://www.baeldung.com/spring-boot-actuators
- https://github.com/making/beansviz-spring-boot-actuator
- https://medium.com/@jaouadirabeb/spring-boot-actuator-in-spring-boot-3-x-a49d30e20245
- https://www.wiz.io/blog/spring-boot-actuator-misconfigurations
- https://www.geeksforgeeks.org/java/spring-boot-actuator/
- https://docs.spring.io/spring-boot/reference/actuator/endpoints.html
- https://www.baeldung.com/spring-show-all-beans
- https://github.com/aigor/spring-beans-visualized
---

# springboot-beans: Detect Springboot Beans Actuator

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IXIrDk66NZvoQmk9Xey_1xoF0Nowqxe5MAPLe7cQ_oLckFdBXqnIt9ENi0DWZk753vduPj8gc2y2ZMZY1O8C7Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：springboot beans
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Displays a complete list of all the Spring beans in the application

## PoC

```yaml
id: springboot-beans

info:
  name: Detect Springboot Beans Actuator
  author: ajaysenr
  severity: low
  description: Displays a complete list of all the Spring beans in the application
  metadata:
    max-request: 2
  tags: springboot,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/beans"
      - "{{BaseURL}}/actuator/beans"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"type"'
          - '"beans"'
          - '"dependencies"'
          - '"scope"'
        condition: and

      - type: status
        status:
          - 200

      - type: word
        words:
          - "application/json"
          - "application/vnd.spring-boot.actuator"
          - "application/vnd.spring-boot.actuator.v1+json"
        condition: or
        part: header
# digest: 4b0a00483046022100d5b8dee89c5f939296b8a34774cda4596fd131c805c7a44d3d723bf3eb5d9143022100a37d12e64e174320b5d3f3d23360d987d9949743ff063ea8bc7186a677d8be18:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_springboot-beans-detect-springboot-beans-actuator.yaml`](../../pocs/2025/2025_springboot-beans-detect-springboot-beans-actuator.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-beans.yaml
- https://docs.spring.io/spring-boot/api/rest/actuator/beans.html
- https://stackoverflow.com/questions/49174700/spring-boot-2-actuator-endpoint-where-is-beans-endpoint
- https://www.baeldung.com/spring-boot-actuators
- https://github.com/making/beansviz-spring-boot-actuator
- https://medium.com/@jaouadirabeb/spring-boot-actuator-in-spring-boot-3-x-a49d30e20245
- https://www.wiz.io/blog/spring-boot-actuator-misconfigurations
- https://www.geeksforgeeks.org/java/spring-boot-actuator/
- https://docs.spring.io/spring-boot/reference/actuator/endpoints.html
- https://www.baeldung.com/spring-show-all-beans
- https://github.com/aigor/spring-beans-visualized
