---
title: 'springboot-flyway: Springboot Flyway API'
cve: ''
severity: 低危
type: ''
vendor: spring
product: Spring Boot Flyway
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-flyway.yaml
biupoc_url: https://poc.biu.life/ti/SJGzA6Dt5zjCx--WBeBJYmNb-_53ULOswthIwbCUzY2yO8J0BsOKSSm5M3mRl4ET3l91N8M
references:
- https://blog.jetbrains.com/idea/2024/11/how-to-use-flyway-for-database-migrations-in-spring-boot-applications/
- https://medium.com/@AlexanderObregon/using-spring-boot-with-flyway-to-manage-database-migrations-8180ce0c9230
- https://www.baeldung.com/database-migrations-with-flyway
- https://docs.spring.io/spring-boot/api/rest/actuator/flyway.html
- https://www.geeksforgeeks.org/springboot/spring-boot-flyway-database/
- https://dev.to/aharmaz/database-migrations-flyway-for-spring-boot-projects-2coi
- https://bell-sw.com/blog/how-to-use-flyway-with-spring-boot/
- https://dev.to/sumanthshastry/flyway-set-up-and-integration-with-spring-boot-a-simple-hands-on-17a8
- https://brunomendola.github.io/flywaydb.org/documentation/api/
- https://oril.co/blog/flyway-with-spring-boot-and-mysql/
- https://documentation.red-gate.com/fd/community-plugins-and-integrations-spring-boot-277579373.html
- https://github.com/ddubson/springboot-flyway-strategy
---

# springboot-flyway: Springboot Flyway API

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SJGzA6Dt5zjCx--WBeBJYmNb-_53ULOswthIwbCUzY2yO8J0BsOKSSm5M3mRl4ET3l91N8M) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Spring Boot Flyway
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

This endpoint to retrieve the migrations

## PoC

```yaml
id: springboot-flyway

info:
  name: Springboot Flyway API
  author: ELSFA7110
  severity: low
  description: This endpoint to retrieve the migrations
  reference:
    - https://docs.spring.io/spring-boot/docs/current/actuator-api/htmlsingle/#flyway
  metadata:
    verified: true
    max-request: 2
  tags: misconfig,springboot,exposure,flyway,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/flyway"
      - "{{BaseURL}}/actuator/flyway"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "flywayBeans"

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
# digest: 4b0a004830460221009645b1c23da8806a816ad81734cf97846d48b87a1f7ba24b5ec371fc14730fbf022100d2b0b72f067927d0c0737774daed46427c1f4bf2460c3fa714ddcf39f75311dd:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_springboot-flyway-springboot-flyway-api.yaml`](../../pocs/2025/2025_springboot-flyway-springboot-flyway-api.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-flyway.yaml
- https://blog.jetbrains.com/idea/2024/11/how-to-use-flyway-for-database-migrations-in-spring-boot-applications/
- https://medium.com/@AlexanderObregon/using-spring-boot-with-flyway-to-manage-database-migrations-8180ce0c9230
- https://www.baeldung.com/database-migrations-with-flyway
- https://docs.spring.io/spring-boot/api/rest/actuator/flyway.html
- https://www.geeksforgeeks.org/springboot/spring-boot-flyway-database/
- https://dev.to/aharmaz/database-migrations-flyway-for-spring-boot-projects-2coi
- https://bell-sw.com/blog/how-to-use-flyway-with-spring-boot/
- https://dev.to/sumanthshastry/flyway-set-up-and-integration-with-spring-boot-a-simple-hands-on-17a8
- https://brunomendola.github.io/flywaydb.org/documentation/api/
- https://oril.co/blog/flyway-with-spring-boot-and-mysql/
- https://documentation.red-gate.com/fd/community-plugins-and-integrations-spring-boot-277579373.html
- https://github.com/ddubson/springboot-flyway-strategy
