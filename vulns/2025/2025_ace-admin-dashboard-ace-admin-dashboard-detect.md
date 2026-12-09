---
title: 'ace-admin-dashboard: Ace Admin Dashboard - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Ace Admin Dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ace-admin-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/ptxGyu8elbXvWeYaOCdTdNq62ivSTyLGT0moS7Lm6QEfotOk0MKSYH_oaOK3NMcBKKQLZXDmir15WzihiQ1s0g
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ace-admin-dashboard.yaml
- https://github.com/jharrvis/ace-admin-template
- https://ace.jeka.by/elements.html
- https://www.xn--b3c3da.com/haclc/dashboard-4.html
- https://cott.org.tt/membersworksystem/external/html_files/index.html
- https://health.hlc.edu.tw/html/dashboard.html
- https://www.jq22.com/demojq22ys/ace-master20161123/
- https://github.com/acamboy/ace-admin
---

# ace-admin-dashboard: Ace Admin Dashboard - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ptxGyu8elbXvWeYaOCdTdNq62ivSTyLGT0moS7Lm6QEfotOk0MKSYH_oaOK3NMcBKKQLZXDmir15WzihiQ1s0g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Ace Admin Dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ace Admin dashboard page was detected.

## PoC

```yaml
id: ace-admin-dashboard

info:
  name: Ace Admin Dashboard - Detect
  author: tess
  severity: medium
  description: Ace Admin dashboard page was detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Dashboard - Ace Admin"
  tags: misconfig,exposure,aceadmin,discovery

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Dashboard - Ace Admin"
          - "overview & stats"
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4b0a0048304602210083c4f4c1a1c801e7ec324886e34f0629eae9986360d99e3601e1f0165eae1e09022100eead930f9ca6d9b3301c2dae59c9e06de002671ed88264f7343bbf477171c786:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ace-admin-dashboard-ace-admin-dashboard-detect.yaml`](../../pocs/2025/2025_ace-admin-dashboard-ace-admin-dashboard-detect.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ace-admin-dashboard.yaml
- https://github.com/jharrvis/ace-admin-template
- https://ace.jeka.by/elements.html
- https://www.xn--b3c3da.com/haclc/dashboard-4.html
- https://cott.org.tt/membersworksystem/external/html_files/index.html
- https://health.hlc.edu.tw/html/dashboard.html
- https://www.jq22.com/demojq22ys/ace-master20161123/
- https://github.com/acamboy/ace-admin
