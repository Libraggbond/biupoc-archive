---
title: 'springboot-sbom: Spring Boot Actuator SBOM - Exposure'
cve: ''
severity: 低危
type: ''
vendor: vmware
product: Spring Boot
published: '2026-05-14'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-sbom.yaml
biupoc_url: https://poc.biu.life/ti/26hO_CmUDCL_vxhd3hXgOHLtOlqzTVF55uZZ7Brc3EpETfbOtfiw95db1ZEB4cljjfT8hpv5SreGUxO13oEaU5aoKTQm_Kw4
references:
- https://spring.io/blog/2024/05/24/sbom-support-in-spring-boot-3-3
- https://piotrminkowski.com/2024/09/05/sbom-with-spring-boot/
- https://docs.spring.io/spring-boot/api/rest/actuator/sbom.html
- https://github.com/DependencyTrack/dependency-track/issues/3751
- https://medium.com/@rahulgorad111/know-what-you-ship-embedding-sboms-into-spring-boot-apps-with-cyclonedx-a72f0c7e1133
- https://www.baeldung.com/spring-boot-actuators
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/25786039838
- https://blogs.jsmon.sh/what-is-spring-boot-actuator-exposure-ways-to-exploit-examples-and-impact/
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/spring-boot-misconfiguration-all-spring-boot-actuator-endpoints-are-web-exposed
---

# springboot-sbom: Spring Boot Actuator SBOM - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/26hO_CmUDCL_vxhd3hXgOHLtOlqzTVF55uZZ7Brc3EpETfbOtfiw95db1ZEB4cljjfT8hpv5SreGUxO13oEaU5aoKTQm_Kw4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Spring Boot
- **收录日期**：2026-05-14
- **PoC 状态**：Public

## 描述

Spring Boot Actuator SBOM endpoint was detected and is exposed without authentication. The endpoint returns a Software Bill of Materials (typically CycloneDX or SPDX JSON) listing every dependency and version shipped with the application, which lets an attacker enumerate the exact library inventory and trivially map it to known CVEs for targeted exploitation.

## PoC

```yaml
id: springboot-sbom

info:
  name: Spring Boot Actuator SBOM - Exposure
  author: koungq
  severity: low
  description: |
    Spring Boot Actuator SBOM endpoint was detected and is exposed without authentication. The endpoint returns a Software Bill of Materials (typically CycloneDX or SPDX JSON) listing every dependency and version shipped with the application, which lets an attacker enumerate the exact library inventory and trivially map it to known CVEs for targeted exploitation.
  reference:
    - https://docs.spring.io/spring-boot/api/rest/actuator/sbom.html
    - https://docs.spring.io/spring-boot/reference/actuator/endpoints.html#actuator.endpoints.sbom
    - https://cyclonedx.org/specification/overview/
    - https://spdx.github.io/spdx-spec/
  classification:
    cwe-id: CWE-200
  remediation: |
    Disable the SBOM actuator endpoint in production or restrict it to internal use only. In application.properties set `management.endpoint.sbom.enabled=false`, or scope actuator exposure with `management.endpoints.web.exposure.include` to only the endpoints you actually need. Place all actuator endpoints behind authentication using Spring Security (e.g. require `ROLE_ACTUATOR`) and bind them to a separate, non-public management port via `management.server.port` / `management.server.address`.
  metadata:
    verified: true
    max-request: 4
    vendor: vmware
    product: spring_boot
    framework: spring-boot
    shodan-query: http.favicon.hash:116323821
  tags: misconfig,exposure,springboot,actuator,sbom

http:
  - method: GET
    path:
      - "{{BaseURL}}/sbom"
      - "{{BaseURL}}/actuator/sbom"
      - "{{BaseURL}}/sbom/application"
      - "{{BaseURL}}/actuator/sbom/application"

    stop-at-first-match: true
    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: header
        words:
          - "application/json"
          - "application/vnd.spring-boot.actuator"
          - "application/vnd.spring-boot.actuator.v1+json"
          - "application/vnd.spring-boot.actuator.v2+json"
          - "application/vnd.spring-boot.actuator.v3+json"
          - "application/vnd.cyclonedx+json"
          - "application/spdx+json"
          - "application/vnd.syft+json"
        condition: or

      - type: dsl
        dsl:
          - 'contains_all(body, "\"ids\"", "\"application\"") || contains_all(body, "\"bomFormat\"", "\"specVersion\"") || contains_all(body, "\"spdxVersion\"", "\"SPDXID\"") || contains_all(body, "\"artifacts\"", "\"source\"")'

      - type: status
        status:
          - 200
# digest: 4a0a0047304502205949fef575f726c0215b3b18e1feb021b05cc783de5f4a08562ac73e00ed8468022100aa3eae28f2ffe59da7e62f82d45bb3f533ba444274352bad8e59adbf7fc9868b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_springboot-sbom-spring-boot-actuator-sbom-exposure.yaml`](../../pocs/2026/2026_springboot-sbom-spring-boot-actuator-sbom-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-sbom.yaml
- https://spring.io/blog/2024/05/24/sbom-support-in-spring-boot-3-3
- https://piotrminkowski.com/2024/09/05/sbom-with-spring-boot/
- https://docs.spring.io/spring-boot/api/rest/actuator/sbom.html
- https://github.com/DependencyTrack/dependency-track/issues/3751
- https://medium.com/@rahulgorad111/know-what-you-ship-embedding-sboms-into-spring-boot-apps-with-cyclonedx-a72f0c7e1133
- https://www.baeldung.com/spring-boot-actuators
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/25786039838
- https://blogs.jsmon.sh/what-is-spring-boot-actuator-exposure-ways-to-exploit-examples-and-impact/
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/spring-boot-misconfiguration-all-spring-boot-actuator-endpoints-are-web-exposed
