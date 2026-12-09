---
title: 'springboot-x-application-context: Spring Boot `X-Application-Context` Header Exposure'
cve: ''
severity: 低危
type: ''
vendor: spring
product: springboot x application context
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-x-application-context.yaml
biupoc_url: https://poc.biu.life/ti/NJnP6ksr0Kv__w3e6V0EcISV6oyHcLLmLwGks8tskC40yvDf_jLVLSua7BT5o00B9KzcgFs4LtUbOwsJxlzXyLSE6RJOcVCTJ1tv8_I-Ibt9WOVATyQUVhuhGiw
references:
- https://pentest-tools.com/vulnerabilities-exploits/spring-boot-x-application-context-header-exposure_28673
- https://github.com/spring-projects/spring-boot/issues/1308
- https://stackoverflow.com/questions/49427409/who-uses-the-x-application-context-header
- https://github.com/spring-projects/spring-boot/issues/14468
- https://docs.spring.io/spring-boot/appendix/application-properties/index.html
- https://akageun.github.io/2018/03/08/boot-application-header.html
- https://github.com/spring-projects/spring-boot/issues/12119
---

# springboot-x-application-context: Spring Boot `X-Application-Context` Header Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NJnP6ksr0Kv__w3e6V0EcISV6oyHcLLmLwGks8tskC40yvDf_jLVLSua7BT5o00B9KzcgFs4LtUbOwsJxlzXyLSE6RJOcVCTJ1tv8_I-Ibt9WOVATyQUVhuhGiw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：springboot x application context
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detected the presence of the X-Application-Context header in HTTP responses, which can expose sensitive application context information.

## PoC

```yaml
id: springboot-x-application-context

info:
  name: Spring Boot `X-Application-Context` Header Exposure
  author: DhiyaneshDK
  severity: low
  description: |
    Detected the presence of the X-Application-Context header in HTTP responses, which can expose sensitive application context information.
  reference:
    - https://github.com/spring-projects/spring-boot/issues/1308
  metadata:
    verified: true
    max-request: 1
    shodan-query: "X-Application-Context"
  tags: springboot,misconfig,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    host-redirects: true
    max-redirects: 2

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'regex("(?m)^X-Application-Context:\\s*\\S.+$", header)'
        condition: and

    extractors:
      - type: regex
        part: header
        group: 1
        regex:
          - '(?m)^X-Application-Context:\s*(\S.+)$'
# digest: 4b0a004830460221008164dc17d8c507629512af605cc10f1b800084e8b6e4e81c3c76dba02b55fe01022100e111de9b6f76e51305f0d27c1392449cac2e0eab4c5745c5af1632f3befb9082:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_springboot-x-application-context-spring-boot-x-application-context-header-exposure.yaml`](../../pocs/2026/2026_springboot-x-application-context-spring-boot-x-application-context-header-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-x-application-context.yaml
- https://pentest-tools.com/vulnerabilities-exploits/spring-boot-x-application-context-header-exposure_28673
- https://github.com/spring-projects/spring-boot/issues/1308
- https://stackoverflow.com/questions/49427409/who-uses-the-x-application-context-header
- https://github.com/spring-projects/spring-boot/issues/14468
- https://docs.spring.io/spring-boot/appendix/application-properties/index.html
- https://akageun.github.io/2018/03/08/boot-application-header.html
- https://github.com/spring-projects/spring-boot/issues/12119
