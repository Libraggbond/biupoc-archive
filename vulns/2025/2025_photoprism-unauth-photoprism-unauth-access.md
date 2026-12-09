---
title: 'photoprism-unauth: PhotoPrism - Unauth Access'
cve: ''
severity: 高危
type: ''
vendor: photoprism
product: PhotoPrism
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/photoprism-unauth.yaml
biupoc_url: https://poc.biu.life/ti/ukvdLWd_53-2-bH3Q4t1veUZSyw-REif5S1BIreyrRqGpsF9yPCWuV0EJZJTARXAlEFEuM9Ve9tXdR5E3A
references:
- https://pentest-tools.com/vulnerabilities-exploits/photoprism-unauth-access_27293
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/photoprism-unauth-exposure.yaml
- https://cve.imfht.com/poc_detail/6640b49f02278c58bd52f23f67ed40e45d7987a2?lang=en
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/23835777812
- https://www.photoprism.app/kb/config-options
- https://docs.photoprism.app/getting-started/
---

# photoprism-unauth: PhotoPrism - Unauth Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ukvdLWd_53-2-bH3Q4t1veUZSyw-REif5S1BIreyrRqGpsF9yPCWuV0EJZJTARXAlEFEuM9Ve9tXdR5E3A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：PhotoPrism
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

PhotoPrism is an AI-powered photos app for the decentralized web. This template detects instances that are accessible without authentication, potentially exposing sensitive user data and photos.

## PoC

```yaml
id: photoprism-unauth

info:
  name: PhotoPrism - Unauth Access
  author: ritikchaddha
  severity: high
  description: |
    PhotoPrism is an AI-powered photos app for the decentralized web. This template detects instances that are accessible without authentication, potentially exposing sensitive user data and photos.
  reference:
    - https://docs.photoprism.app/getting-started/
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"PhotoPrism"
    fofa-query: title="PhotoPrism"
  tags: photoprism,misconfig,unauth,vuln

http:
  - raw:
      - |
        GET /api/v1/config HTTP/1.1
        Host: {{Hostname}}

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "mode\":\"user", "PhotoPrism")'
          - 'contains(content_type, "application/json")'
        condition: and
# digest: 4b0a00483046022100ecaf999eaf3b252405db89b30708233fb97a6e59ac9ab1613a36499eed0200ff022100a0a831d4e269a73c72e00dd97638862b5969f905ac19d12205a2431e1b95bb62:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_photoprism-unauth-photoprism-unauth-access.yaml`](../../pocs/2025/2025_photoprism-unauth-photoprism-unauth-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/photoprism-unauth.yaml
- https://pentest-tools.com/vulnerabilities-exploits/photoprism-unauth-access_27293
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/photoprism-unauth-exposure.yaml
- https://cve.imfht.com/poc_detail/6640b49f02278c58bd52f23f67ed40e45d7987a2?lang=en
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/23835777812
- https://www.photoprism.app/kb/config-options
- https://docs.photoprism.app/getting-started/
