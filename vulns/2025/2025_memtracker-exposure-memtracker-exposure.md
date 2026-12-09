---
title: 'memtracker-exposure: MemTracker - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: MemTracker
published: '2025-12-02'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/memtracker-exposure.yaml
biupoc_url: https://poc.biu.life/ti/v-tjINWBEZrgXgLRk_ruO2abm8d0OaGD1KsNgK_ed99XGA9rn_veL1DVOgyhy-e79U60rjHmUig
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/memtracker-exposure.yaml
- https://s4e.io/tools/memtracker-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.3
- https://cve.imfht.com/poc_detail/1fe7431a4c5d752bac188abf2c17bb45b02c484b
- https://t3rry1ng.com/blog/nuclei-poc-2025-11-29
---

# memtracker-exposure: MemTracker - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/v-tjINWBEZrgXgLRk_ruO2abm8d0OaGD1KsNgK_ed99XGA9rn_veL1DVOgyhy-e79U60rjHmUig) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：MemTracker
- **收录日期**：2025-12-02
- **PoC 状态**：Public

## 描述

MemTracker was detected and appeared to be accessible without authentication.

## PoC

```yaml
id: memtracker-exposure

info:
  name: MemTracker - Exposure
  author: DhiyaneshDk
  severity: high
  description: |
    MemTracker was detected and appeared to be accessible without authentication.
  classification:
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"memtracker"
  tags: memtracker,misconfig,unauth,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/mem_tracker"

    matchers:
      - type: dsl
        dsl:
          - 'contains_all(body, "MemTracker","Configs")'
          - 'status_code == 200'
        condition: and
# digest: 490a00463044021f4e06fcc1b4859ab1c06a7dc9e18ae8bf0e233766432f07e1f81ec77cc29c9c022100c9b39295404c899b5d9c482c537e8e792544c04de75a7281411ea3e573716604:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_memtracker-exposure-memtracker-exposure.yaml`](../../pocs/2025/2025_memtracker-exposure-memtracker-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/memtracker-exposure.yaml
- https://s4e.io/tools/memtracker-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.3
- https://cve.imfht.com/poc_detail/1fe7431a4c5d752bac188abf2c17bb45b02c484b
- https://t3rry1ng.com/blog/nuclei-poc-2025-11-29
