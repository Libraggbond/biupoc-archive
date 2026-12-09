---
title: 'pghero-dashboard-exposure: PgHero Dashboard Exposure Panel - Detect'
cve: ''
severity: 中危
type: ''
vendor: pghero_project
product: pghero
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/pghero-dashboard-exposure.yaml
biupoc_url: https://poc.biu.life/ti/a37paLTd_9bbwi6B2ncmTVyZzNEWrVwNr5vaBtgnmUnAwyecbdbqhbnv2_7b_nOczKY0CHBLqmCUQ4wIgaCdCrWZHrW6S5bOfl_P0fqH
references:
- https://s4e.io/tools/pghero-dashboard-exposure-scanner
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/pghero-dashboard-exposure.yaml
- https://github.com/projectdiscovery/nuclei/issues/6397
- https://github.com/ankane/pghero
---

# pghero-dashboard-exposure: PgHero Dashboard Exposure Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/a37paLTd_9bbwi6B2ncmTVyZzNEWrVwNr5vaBtgnmUnAwyecbdbqhbnv2_7b_nOczKY0CHBLqmCUQ4wIgaCdCrWZHrW6S5bOfl_P0fqH) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：pghero
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

PgHero Dashboard Exposure panel was detected.

## PoC

```yaml
id: pghero-dashboard-exposure

info:
  name: PgHero Dashboard Exposure Panel - Detect
  author: DhiyaneshDk
  severity: medium
  description: PgHero Dashboard Exposure panel was detected.
  reference:
    - https://github.com/ankane/pghero
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
    cpe: cpe:2.3:a:pghero_project:pghero:*:*:*:*:ruby:*:*:*
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"PgHero"
    product: pghero
    vendor: pghero_project
  tags: exposure,panel,pghero,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/connections"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "<title>PgHero / Connections</title>"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100fdaf897a7a8e754cf5f73b7a1e334ed3aec479a1bd0bae26a31266292e4e971002201341c1d9fd7bbc32a485202fc8059b25435a948ed45ca107b11f156583eb81ae:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_pghero-dashboard-exposure-pghero-dashboard-exposure-panel-detect.yaml`](../../pocs/2025/2025_pghero-dashboard-exposure-pghero-dashboard-exposure-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/pghero-dashboard-exposure.yaml
- https://s4e.io/tools/pghero-dashboard-exposure-scanner
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/pghero-dashboard-exposure.yaml
- https://github.com/projectdiscovery/nuclei/issues/6397
- https://github.com/ankane/pghero
