---
title: 'traefik-api-enabled: Traefik API - enabled'
cve: ''
severity: 低危
type: ''
vendor: traefik
product: Traefik
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/traefik-api-enabled.yaml
biupoc_url: https://poc.biu.life/ti/vo2VZ3-ERnaqRvsubNIn0IgyFv1xqQyHPxOGKYLjNGWeRv0hkEI4a0w-S1VY1H9mvv3mCa8jtBQ
references:
- https://pentest-tools.com/vulnerabilities-exploits/traefik-api-enabled_27157
- https://doc.traefik.io/traefik/operations/dashboard/
- https://doc.traefik.io/traefik/operations/api/
- https://dokku.com/docs/networking/proxies/traefik/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.3
- https://community.traefik.io/t/enabling-the-api-in-production-pros-cons/10170
- https://traefik-manager.xyzlab.dev/tab-routes
- https://doc.traefik.io/traefik/v2.0/operations/api/
---

# traefik-api-enabled: Traefik API - enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vo2VZ3-ERnaqRvsubNIn0IgyFv1xqQyHPxOGKYLjNGWeRv0hkEI4a0w-S1VY1H9mvv3mCa8jtBQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Traefik
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Traefik API is publicly accessible.It could expose sensitive routing, middleware, and service configuration details.

## PoC

```yaml
id: traefik-api-enabled

info:
  name: Traefik API - enabled
  author: DhiyaneshDK
  severity: low
  description: |
    Traefik API is publicly accessible.It could expose sensitive routing, middleware, and service configuration details.
  reference:
    - https://doc.traefik.io/traefik/operations/api/
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.title:"Traefik"
  tags: traefik,exposure,apis,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/api/rawdata"
      - "{{BaseURL}}/api/http/routers"

    stop-at-first-match: true
    matchers:
      - type: dsl
        name: rawdata
        dsl:
          - status_code_1 == 200
          - contains(content_type_1, 'application/json')
          - contains_all(body_1, '\"routers\":', '\"service\":')
        condition: and

      - type: dsl
        name: routes
        dsl:
          - status_code_2 == 200
          - contains(content_type_2, 'application/json')
          - contains_all(body_2, '\"entryPoints\":', '\"service\":')
        condition: and
# digest: 4b0a00483046022100c07c9923fdfcadcf22251b8e342b01098440d4a7bc2ad6050b7c9dc24f3bda88022100dfe3019a70fd7165e201c52dcfb2ebb924cb95ffb4a99449c2a4e0ea7f61efff:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_traefik-api-enabled-traefik-api-enabled.yaml`](../../pocs/2025/2025_traefik-api-enabled-traefik-api-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/traefik-api-enabled.yaml
- https://pentest-tools.com/vulnerabilities-exploits/traefik-api-enabled_27157
- https://doc.traefik.io/traefik/operations/dashboard/
- https://doc.traefik.io/traefik/operations/api/
- https://dokku.com/docs/networking/proxies/traefik/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.3
- https://community.traefik.io/t/enabling-the-api-in-production-pros-cons/10170
- https://traefik-manager.xyzlab.dev/tab-routes
- https://doc.traefik.io/traefik/v2.0/operations/api/
