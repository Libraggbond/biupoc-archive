---
title: 'meilisearch-unauth: Meilisearch - Unauthenticated Index Exposure'
cve: ''
severity: 中危
type: ''
vendor: meilisearch
product: meilisearch
published: '2026-11-11'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/meilisearch-unauth.yaml
biupoc_url: https://poc.biu.life/ti/80scq6eJmZ6proexAyk-WeiIuxsxGPoOUxbeLryN_Ut7eKIednlpvGw5IPtKLMmqUj9VJ_fYmkNV97jvEb98l-isUG3Uy1HV7L8UjQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/meilisearch-unauth.yaml
---

# meilisearch-unauth: Meilisearch - Unauthenticated Index Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/80scq6eJmZ6proexAyk-WeiIuxsxGPoOUxbeLryN_Ut7eKIednlpvGw5IPtKLMmqUj9VJ_fYmkNV97jvEb98l-isUG3Uy1HV7L8UjQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：meilisearch
- **收录日期**：2026-11-11
- **PoC 状态**：Public

## 描述

Meilisearch ships without a master key by default. Instances deployed without one expose the index API to any network-reachable client: an unauthenticated GET /indexes returns the full index listing, and the same unauthenticated access allows searching the documents inside those indexes.

## PoC

```yaml
id: meilisearch-unauth

info:
  name: Meilisearch - Unauthenticated Index Exposure
  author: HaroonArshad-53
  severity: medium
  description: |
    Meilisearch ships without a master key by default. Instances deployed without one expose the index API to any network-reachable client: an unauthenticated GET /indexes returns the full index listing, and the same unauthenticated access allows searching the documents inside those indexes.
  remediation: |
    Set a master key via the MEILI_MASTER_KEY environment variable (or the --master-key flag) to enforce API-key authentication, and restrict network access to the Meilisearch instance.
  reference:
    - https://www.meilisearch.com/docs/reference/api/overview
    - https://www.meilisearch.com/docs/learn/security/master_key
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-306
  metadata:
    verified: true
    max-request: 1
    vendor: meilisearch
    product: meilisearch
    shodan-query: http.html:"Meilisearch"
    fofa-query: body="Meilisearch"
  tags: meilisearch,exposure,misconfig,unauth,search

http:
  - method: GET
    path:
      - "{{BaseURL}}/indexes"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"results":'
          - '"offset":'
          - '"limit":'
          - '"total":'
        condition: and

      - type: word
        part: header
        words:
          - "application/json"

      - type: status
        status:
          - 200
# digest: 4a0a004730450221009b9523d87e5117419b6d4cca7c0ea6ec207eecc1a40f6ef307bb531cd659ae8c0220747e9b49a8cdae2919d18568303720b077cf799362a261bc33f91682bf98abcf:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_meilisearch-unauth-meilisearch-unauthenticated-index-exposure.yaml`](../../pocs/2026/2026_meilisearch-unauth-meilisearch-unauthenticated-index-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/meilisearch-unauth.yaml
