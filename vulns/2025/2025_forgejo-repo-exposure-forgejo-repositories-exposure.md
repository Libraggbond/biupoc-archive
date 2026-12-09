---
title: 'forgejo-repo-exposure: Forgejo Repositories - Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Forgejo Repositories
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/forgejo-repo-exposure.yaml
biupoc_url: https://poc.biu.life/ti/8B0g5JzPbRuJsh8yhnp6jFrQasRfDSRpe8O3LhM35S0DzRHN7VZLVmQOc0BkoGsQcc1ON1MxMVJs775eR3kzzGCC2w
references:
- https://s4e.io/tools/forgejo-repositories-exposure-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.1
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/forgejo-repo-exposure.yaml
---

# forgejo-repo-exposure: Forgejo Repositories - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8B0g5JzPbRuJsh8yhnp6jFrQasRfDSRpe8O3LhM35S0DzRHN7VZLVmQOc0BkoGsQcc1ON1MxMVJs775eR3kzzGCC2w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Forgejo Repositories
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The Forgejo repo is being exposed publically.

## PoC

```yaml
id: forgejo-repo-exposure

info:
  name: Forgejo Repositories - Exposure
  author: DhiyaneshDK
  severity: medium
  description: |
    The Forgejo repo is being exposed publically.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"Forgejo"
  tags: misconfig,exposure,forgejo,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/explore/repos"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Powered by Forgejo'
          - 'Explore</a>'
          - 'Repositories'
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100d28958923f4717092ab02d1212e03c3f2bca51e6956b9285ef535393912e8597022100a52c21dd98d1c5c23336056abdbfdaabf4b421f952267da715ef754fbc5181d4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_forgejo-repo-exposure-forgejo-repositories-exposure.yaml`](../../pocs/2025/2025_forgejo-repo-exposure-forgejo-repositories-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/forgejo-repo-exposure.yaml
- https://s4e.io/tools/forgejo-repositories-exposure-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.1
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/forgejo-repo-exposure.yaml
