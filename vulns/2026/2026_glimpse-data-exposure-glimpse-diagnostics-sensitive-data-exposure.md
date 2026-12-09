---
title: 'glimpse-data-exposure: Glimpse Diagnostics - Sensitive Data Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Glimpse Diagnostics
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/glimpse-data-exposure.yaml
biupoc_url: https://poc.biu.life/ti/x4ck4ukCqTpkKuTUGx5h26wCgr6IzlfytCPgp-JriUz_gHmq88QU4vXZr79KpJL2UgfsPUWAB8EAhYv_b0U_i8KjCcxTsS_iC95t_2ueoWU
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposures/configs/glimpse-data-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/glimpse-diagnostics-sensitive-data-exposure_28334
- https://s4e.io/tools/glimpse-diagnostics-sensitive-data-exposure-deteciton-scanner
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.6
---

# glimpse-data-exposure: Glimpse Diagnostics - Sensitive Data Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/x4ck4ukCqTpkKuTUGx5h26wCgr6IzlfytCPgp-JriUz_gHmq88QU4vXZr79KpJL2UgfsPUWAB8EAhYv_b0U_i8KjCcxTsS_iC95t_2ueoWU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Glimpse Diagnostics
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

Detected Glimpse diagnostics endpoint. Glimpse is a .NET diagnostics tool that reveals detailed request information, server configuration, SQL queries, connection strings, and session data.

## PoC

```yaml
id: glimpse-data-exposure

info:
  name: Glimpse Diagnostics - Sensitive Data Exposure
  author: 0x_Akoko
  severity: high
  description: |
    Detected Glimpse diagnostics endpoint. Glimpse is a .NET diagnostics tool that reveals detailed request information, server configuration, SQL queries, connection strings, and session data.
  reference:
    - https://getglimpse.com/
    - https://github.com/Glimpse/Glimpse
  classification:
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 2
    shodan-query: html:"Glimpse.axd"
    fofa-query: body="Glimpse.axd"
  tags: exposure,misconfig,dotnet,glimpse,debug,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/glimpse.axd"
      - "{{BaseURL}}/Glimpse.axd"

    stop-at-first-match: true
    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "Glimpse - Configuration Page", "Turn Glimpse On", "getglimpse.com")'
        condition: and
# digest: 4a0a00473045022100f59ddab79d764cea63ae30efe2f74bd13aa7abf2fe87372b9efbf9c72e9f31e50220356f1680c7fbda9b5505cd3f2ff015462a19e74d65a5edc1143450301e485515:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_glimpse-data-exposure-glimpse-diagnostics-sensitive-data-exposure.yaml`](../../pocs/2026/2026_glimpse-data-exposure-glimpse-diagnostics-sensitive-data-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/glimpse-data-exposure.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposures/configs/glimpse-data-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/glimpse-diagnostics-sensitive-data-exposure_28334
- https://s4e.io/tools/glimpse-diagnostics-sensitive-data-exposure-deteciton-scanner
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.6
