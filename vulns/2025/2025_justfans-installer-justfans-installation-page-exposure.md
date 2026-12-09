---
title: 'justfans-installer: JustFans Installation Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: JustFansInstaller
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/justfans-installer.yaml
biupoc_url: https://poc.biu.life/ti/ndPyBUFqZfsDTidWmDTIN00HPr7YgnEg72n4uZC9NxQL4QvjPfnkOQSUiw-TrzVd_OC4V0xb7oVQKLEeB8YY5cZMoQLeC3T343M
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/justfans-installer.yaml
---

# justfans-installer: JustFans Installation Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ndPyBUFqZfsDTidWmDTIN00HPr7YgnEg72n4uZC9NxQL4QvjPfnkOQSUiw-TrzVd_OC4V0xb7oVQKLEeB8YY5cZMoQLeC3T343M) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：JustFansInstaller
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed JustFans Setup page.

## PoC

```yaml
id: justfans-installer

info:
  name: JustFans Installation Page - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Detects exposed JustFans Setup page.
  reference:
    - https://codecanyon.net/item/justfans-premium-content-creators-saas-platform/35154898
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"Install the script - JustFans"
  tags: misconfig,install,exposure,justfans,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Install the script - JustFans"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100c26c29649c4a5ab2ecb93bc55b3e2cd41687b0fcee4e9eb06e4fff4536c12feb022029bdbcd122b33156c3de18c6a3ab3038f07b8713932114e41100b3ed1b383508:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_justfans-installer-justfans-installation-page-exposure.yaml`](../../pocs/2025/2025_justfans-installer-justfans-installation-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/justfans-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/justfans-installer.yaml
