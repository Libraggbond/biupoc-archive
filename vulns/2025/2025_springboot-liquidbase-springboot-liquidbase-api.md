---
title: 'springboot-liquidbase: Springboot Liquidbase API'
cve: ''
severity: 低危
type: ''
vendor: ''
product: springboot liquidbase
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-liquidbase.yaml
biupoc_url: https://poc.biu.life/ti/M7vcahOWAFa4CdaBOfUWFv9Wk-dosA7iJX6r65ACMhN2Euvn9W88sEHjLIHlLQPSGY4MGZf_g1Ec
references:
- https://contribute.liquibase.com/extensions-integrations/directory/integration-docs/springboot/
- https://docs.spring.io/spring-boot/api/rest/actuator/liquibase.html
- https://medium.com/@cat.edelveis/using-liquibase-with-spring-boot-tutorial-79245a0b79a6
- https://bell-sw.com/blog/how-to-use-liquibase-with-spring-boot/
- https://dev.to/aharmaz/liquibase-for-spring-boot-projects-5hf6
- https://support.liquibase.com/hc/en-us/articles/35743004661275-Using-Liquibase-Secure-Pro-with-Spring-Boot
- https://mvnrepository.com/artifact/org.springframework.boot/spring-boot-starter-liquibase
- https://docs.spring.io/spring-boot/docs/current/api/org/springframework/boot/liquibase/
- https://github.com/pcalouche/spring-boot-liquibase
- https://www.baeldung.com/liquibase-refactor-schema-of-java-app
---

# springboot-liquidbase: Springboot Liquidbase API

> 数据来源：[BiuPoC](https://poc.biu.life/ti/M7vcahOWAFa4CdaBOfUWFv9Wk-dosA7iJX6r65ACMhN2Euvn9W88sEHjLIHlLQPSGY4MGZf_g1Ec) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：springboot liquidbase
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

This liquibase endpoint provides information about database changes

## PoC

```yaml
id: springboot-liquidbase

info:
  name: Springboot Liquidbase API
  author: ELSFA7110
  severity: low
  description: This liquibase endpoint provides information about database changes
  reference:
    - https://docs.spring.io/spring-boot/docs/current/actuator-api/htmlsingle/#liquibase
  metadata:
    verified: true
    max-request: 2
  tags: misconfig,springboot,exposure,liquibase,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/liquibase"
      - "{{BaseURL}}/actuator/liquibase"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'liquibase'
          - '"FILENAME":"'
        condition: and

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
# digest: 4a0a00473045022100f61ea9174dbba4e36a688df382e0e411357bb3291218ec2f54819379cfced0f8022017cdf3d41a189374f45fb1931322d4225cb4cc8bf0357545cdb3b95fdf9eb90e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_springboot-liquidbase-springboot-liquidbase-api.yaml`](../../pocs/2025/2025_springboot-liquidbase-springboot-liquidbase-api.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-liquidbase.yaml
- https://contribute.liquibase.com/extensions-integrations/directory/integration-docs/springboot/
- https://docs.spring.io/spring-boot/api/rest/actuator/liquibase.html
- https://medium.com/@cat.edelveis/using-liquibase-with-spring-boot-tutorial-79245a0b79a6
- https://bell-sw.com/blog/how-to-use-liquibase-with-spring-boot/
- https://dev.to/aharmaz/liquibase-for-spring-boot-projects-5hf6
- https://support.liquibase.com/hc/en-us/articles/35743004661275-Using-Liquibase-Secure-Pro-with-Spring-Boot
- https://mvnrepository.com/artifact/org.springframework.boot/spring-boot-starter-liquibase
- https://docs.spring.io/spring-boot/docs/current/api/org/springframework/boot/liquibase/
- https://github.com/pcalouche/spring-boot-liquibase
- https://www.baeldung.com/liquibase-refactor-schema-of-java-app
