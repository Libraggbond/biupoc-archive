---
title: 'exposed-alps-spring: Exposed Spring Data REST Application-Level Profile Semantics (ALPS)'
cve: ''
severity: 中危
type: ''
vendor: spring
product: exposed-alps-spring
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/exposed-alps-spring.yaml
biupoc_url: https://poc.biu.life/ti/dVoPz4YK753TaBJwIPado2pdqEmq2gyiLb1T2Plw34uoHTMHBslkiJcFts0iKNHawV4lOLQ4M0HrZDSIWYhdXMbctPg3lYma57fBDhqDQBYrrDSko77iH0XnnWLRMAw3NSz5J0NErdI
references:
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/exposed-alps-spring.yaml
- https://github.com/0xmaximus/final_freaking_nuclei_templates
- https://docs.spring.io/spring-data/rest/reference/metadata.html
- https://niemand.com.ar/2021/01/08/exploiting-application-level-profile-semantics-apls-from-spring-data-rest/
- https://docs.spring.io/spring-data/rest/docs/current-SNAPSHOT/reference/html/
- https://github.com/Elsfa7-110/kenzer-templates
---

# exposed-alps-spring: Exposed Spring Data REST Application-Level Profile Semantics (ALPS)

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dVoPz4YK753TaBJwIPado2pdqEmq2gyiLb1T2Plw34uoHTMHBslkiJcFts0iKNHawV4lOLQ4M0HrZDSIWYhdXMbctPg3lYma57fBDhqDQBYrrDSko77iH0XnnWLRMAw3NSz5J0NErdI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：exposed-alps-spring
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Exposed Spring Data profile semantics is exposed.

## PoC

```yaml
id: exposed-alps-spring

info:
  name: Exposed Spring Data REST Application-Level Profile Semantics (ALPS)
  author: dwisiswant0
  severity: medium
  description: Exposed Spring Data profile semantics is exposed.
  reference:
    - https://niemand.com.ar/2021/01/08/exploiting-application-level-profile-semantics-apls-from-spring-data-rest/
  metadata:
    max-request: 3
  tags: exposure,spring,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/profile"
      - "{{BaseURL}}/api/profile"
      - "{{BaseURL}}/alps/profile"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "_links"
          - "/alps/"
          - "profile"
        condition: and
        part: body

      - type: word
        words:
          - "application/hal+json"
        part: header

      - type: status
        status:
          - 200
# digest: 490a00463044022013683171125394c32e8eafb36866a18b7bc62af2462a0c610f5e04b0007e0ae7022078f23723771230a7ee786f7ac63fd749d2162473ef814f0323670d323dd581e5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_exposed-alps-spring-exposed-spring-data-rest-application-level-profile-semantics-alps.yaml`](../../pocs/2025/2025_exposed-alps-spring-exposed-spring-data-rest-application-level-profile-semantics-alps.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/exposed-alps-spring.yaml
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/exposed-alps-spring.yaml
- https://github.com/0xmaximus/final_freaking_nuclei_templates
- https://docs.spring.io/spring-data/rest/reference/metadata.html
- https://niemand.com.ar/2021/01/08/exploiting-application-level-profile-semantics-apls-from-spring-data-rest/
- https://docs.spring.io/spring-data/rest/docs/current-SNAPSHOT/reference/html/
- https://github.com/Elsfa7-110/kenzer-templates
