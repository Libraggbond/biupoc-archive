---
title: 'atlantis-dashboard: Atlantis Dashboard - Exposure'
cve: ''
severity: 中危
type: ''
vendor: runatlantis
product: atlantis-dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/atlantis-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/3tI8TzKEIj9jxdFZ665wYj8n_8u3WF-a3Q4fPd5F3pvjjlX7-B81Cw-noptK9-QwCI3MPtDjRH7t4rSDNQ
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.4
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/atlantis-detect.yaml
- https://github.com/dhiyaneshdk
---

# atlantis-dashboard: Atlantis Dashboard - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3tI8TzKEIj9jxdFZ665wYj8n_8u3WF-a3Q4fPd5F3pvjjlX7-B81Cw-noptK9-QwCI3MPtDjRH7t4rSDNQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：atlantis-dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Atlantis Dashboard was discovered.

## PoC

```yaml
id: atlantis-dashboard

info:
  name: Atlantis Dashboard - Exposure
  author: DhiyaneshDK
  severity: medium
  description: |
    Atlantis Dashboard was discovered.
  metadata:
    verified: true
    max-request: 1
    vendor: runatlantis
    product: atlantis
    shodan-query: http.favicon.hash:"-1706783005"
    fofa-query: icon_hash=-1706783005
  tags: misconfig,atlantis,runatlantis,exposure,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<span>Repository</span>"
          - "<span>Project</span>"
          - "<span>Workspace</span>"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100ac28cc009b39d29920b33b2c38c10480700900ecaa0c034856b4d490b409651c0220764d0719d1183c4bad921273a3c3da9f9e6c1eff86bc0710915fea650edacb72:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_atlantis-dashboard-atlantis-dashboard-exposure.yaml`](../../pocs/2025/2025_atlantis-dashboard-atlantis-dashboard-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/atlantis-dashboard.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.4
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/atlantis-detect.yaml
- https://github.com/dhiyaneshdk
