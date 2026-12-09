---
title: 'transmission-dashboard: Transmission Dashboard - Detect'
cve: ''
severity: 中危
type: ''
vendor: transmissionbt
product: Transmission Dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/transmission-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/zl41fXSOlGUF6WDnnGaaeapWSfLT2snG217m7CjYtIf1-PJnt7Q1WUsAFbxR63SaP8IIWunZC-JEc5HSl54m7w
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/misconfiguration/transmission-dashboard.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.3.7
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
---

# transmission-dashboard: Transmission Dashboard - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zl41fXSOlGUF6WDnnGaaeapWSfLT2snG217m7CjYtIf1-PJnt7Q1WUsAFbxR63SaP8IIWunZC-JEc5HSl54m7w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Transmission Dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Transmission dashboard was detected.

## PoC

```yaml
id: transmission-dashboard

info:
  name: Transmission Dashboard - Detect
  author: fabaff
  severity: medium
  description: Transmission dashboard was detected.
  reference:
    - https://transmissionbt.com/
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
    cpe: cpe:2.3:a:transmissionbt:transmission:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.title:"Transmission Web Interface"
    product: transmission
    vendor: transmissionbt
  tags: misconfig,transmission,exposure,dashboard,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/transmission/web/"

    host-redirects: true
    max-redirects: 2

    matchers-condition: or
    matchers:
      - type: word
        part: body
        words:
          - 'The Transmission Project'
          - 'Transmission Web Interface'
        condition: and

      - type: word
        part: server
        words:
          - 'Transmission'
# digest: 490a00463044022078f097b6473c29fa34070ec46511fdd7e51d7e08508935852d915bc2255c0e0c022076aa07368d426240feddcbcc9076400e0070dce15f3a5e46fa89f3d199ae6f58:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_transmission-dashboard-transmission-dashboard-detect.yaml`](../../pocs/2025/2025_transmission-dashboard-transmission-dashboard-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/transmission-dashboard.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/misconfiguration/transmission-dashboard.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.3.7
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
