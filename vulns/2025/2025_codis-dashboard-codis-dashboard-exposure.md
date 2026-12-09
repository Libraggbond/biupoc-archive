---
title: 'codis-dashboard: Codis Dashboard Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: codis dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/codis-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/hQziku59gsskdpHd8DWD4lTtI7sEMoE3rxSu_bmNvZQGap1XwnPcpy4IBJVgpDYWuT3cll29SpQ
references:
- https://s4e.io/tools/codis-security-misconfiguration-scanner
- https://changes.detectify.com/
- https://github.com/projectdiscovery/nuclei-templates
- https://www.scribd.com/document/750003702/nykaa
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.8
- https://github.com/CodisLabs/codis
- https://github.com/projectdiscovery/nuclei
---

# codis-dashboard: Codis Dashboard Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hQziku59gsskdpHd8DWD4lTtI7sEMoE3rxSu_bmNvZQGap1XwnPcpy4IBJVgpDYWuT3cll29SpQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：codis dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Codis Dashboard is exposed.

## PoC

```yaml
id: codis-dashboard

info:
  name: Codis Dashboard Exposure
  author: tess
  severity: low
  description: Codis Dashboard is exposed.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Codis • Dashboard"
  tags: misconfig,exposure,codis,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Codis • Dashboard"
          - "Sessions"
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 490a0046304402205687942966e0d304152a7a1ab93ce06637a15a969adae8df61095fb5f3de319b02200a05dd50572bf19606bbc2ebf9fb6adf51c8b963abe7841c2dd45d7b6ce2cd95:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_codis-dashboard-codis-dashboard-exposure.yaml`](../../pocs/2025/2025_codis-dashboard-codis-dashboard-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/codis-dashboard.yaml
- https://s4e.io/tools/codis-security-misconfiguration-scanner
- https://changes.detectify.com/
- https://github.com/projectdiscovery/nuclei-templates
- https://www.scribd.com/document/750003702/nykaa
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.8
- https://github.com/CodisLabs/codis
- https://github.com/projectdiscovery/nuclei
