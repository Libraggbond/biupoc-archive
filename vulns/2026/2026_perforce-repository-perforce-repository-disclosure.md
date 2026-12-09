---
title: 'perforce-repository: Perforce Repository Disclosure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Perforce Repository
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/perforce-repository.yaml
biupoc_url: https://poc.biu.life/ti/bNnT2b30rI8d3SYy_z-04_r0sDCv4QKlv8MU5HtLr-uKfsde2dKHr7bwvfeH36dE-Y1gsmhUp9CU01vGIrQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/perforce-repository.yaml
- https://pentest-tools.com/vulnerabilities-exploits/perforce-repository-disclosure_28681
- https://www.securityweek.com/unsecured-perforce-servers-expose-sensitive-data-from-major-orgs/
- https://www.thecybersignal.com/p4wned-insecure-defaults-in-perforce-helix-core-expose-global-intellectual-property/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
---

# perforce-repository: Perforce Repository Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bNnT2b30rI8d3SYy_z-04_r0sDCv4QKlv8MU5HtLr-uKfsde2dKHr7bwvfeH36dE-Y1gsmhUp9CU01vGIrQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Perforce Repository
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detected an exposed .p4ignore file, which could have revealed ignored files, sensitive paths, or developer-specific information useful for further enumeration.

## PoC

```yaml
id: perforce-repository

info:
  name: Perforce Repository Disclosure
  author: DhiyaneshDk
  severity: low
  description: |
    Detected an exposed .p4ignore file, which could have revealed ignored files, sensitive paths, or developer-specific information useful for further enumeration.
  reference:
    - https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/P4IGNORE.html
  metadata:
    max-request: 1
    verified: true
    shodan-query: html:"Perforce"
  tags: exposure,perforce,repo,disclosure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.p4ignore"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "*.log"
          - "yarn-error.log"
        condition: or

      - type: word
        part: content_type
        words:
          - "application/octet-stream"

      - type: dsl
        dsl:
          - "!contains_any(tolower(body), '<html','<body','<!doctype')"

      - type: status
        status:
          - 200
# digest: 490a004630440220419223bf0bdc51c2428aa08aaf334e5ba235bc1f6eb480e27495c10f052868f302204d9dd76da847e1540c960e2326f9cd9b3f90099b3680bb392776a3e0d20221ed:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_perforce-repository-perforce-repository-disclosure.yaml`](../../pocs/2026/2026_perforce-repository-perforce-repository-disclosure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/perforce-repository.yaml
- https://pentest-tools.com/vulnerabilities-exploits/perforce-repository-disclosure_28681
- https://www.securityweek.com/unsecured-perforce-servers-expose-sensitive-data-from-major-orgs/
- https://www.thecybersignal.com/p4wned-insecure-defaults-in-perforce-helix-core-expose-global-intellectual-property/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
