---
title: 'clockwork-dashboard-exposure: Clockwork Dashboard Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Clockwork Dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/clockwork-dashboard-exposure.yaml
biupoc_url: https://poc.biu.life/ti/v6-0YtWlUqnxD73u88ewJ_rdMZHs_71aC-wlHx376oGu2AGPQ9mEv_QKgtM7SjtZbAkeNgWDyw0PpxTJy8ZoOA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/clockwork-dashboard-exposure.yaml
- https://s4e.io/tools/clockwork-dashboard-exposure-vulnerability-scanner
- https://docs.horizon3.ai/knowledge_base/weaknesses/H3-2025-0031/
- https://github.com/0xmaximus/final_freaking_nuclei_templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.4.2
---

# clockwork-dashboard-exposure: Clockwork Dashboard Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/v6-0YtWlUqnxD73u88ewJ_rdMZHs_71aC-wlHx376oGu2AGPQ9mEv_QKgtM7SjtZbAkeNgWDyw0PpxTJy8ZoOA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Clockwork Dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Clockwork Dashboard is exposed.

## PoC

```yaml
id: clockwork-dashboard-exposure

info:
  name: Clockwork Dashboard Exposure
  author: dhiyaneshDk
  severity: high
  description: Clockwork Dashboard is exposed.
  reference:
    - https://github.com/detectify/ugly-duckling/blob/master/modules/crowdsourced/clockwork-dashboard-exposure.json
  metadata:
    max-request: 1
  tags: exposure,unauth,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/__clockwork/latest"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"id":'
          - '"version":'
          - '"method":'
          - '"url":'
          - '"time":'
        part: body
        condition: and

      - type: word
        words:
          - "application/json"
        part: header
# digest: 4a0a0047304502201871111b0175a8480d075037cae3b746927fbb76a2759fc880680ae268e34fcb022100b755714d96249052f293ee37521a80c85efda6d270d36fc6ee088dc7eccd2dae:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_clockwork-dashboard-exposure-clockwork-dashboard-exposure.yaml`](../../pocs/2025/2025_clockwork-dashboard-exposure-clockwork-dashboard-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/clockwork-dashboard-exposure.yaml
- https://s4e.io/tools/clockwork-dashboard-exposure-vulnerability-scanner
- https://docs.horizon3.ai/knowledge_base/weaknesses/H3-2025-0031/
- https://github.com/0xmaximus/final_freaking_nuclei_templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.4.2
