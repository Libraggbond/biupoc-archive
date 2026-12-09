---
title: 'gocd-unauth-dashboard: GoCd Unauth Dashboard'
cve: ''
severity: 中危
type: ''
vendor: thoughtworks
product: gocd
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/gocd/gocd-unauth-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/IS2xp1OcHEHGlQxOifXx_8MgHZYsM7yPPpuoFRFT3dZroQOaxXX83DSRie26PKcmGw5irsuug3SgmQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/misconfiguration/gocd/gocd-unauth-dashboard.yaml
- https://censys.com/blog/gocd-unauthenticated-takeover
- https://x.com/dhiyaneshdk/status/1456635009830252552
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/gocd-unauth-dashboard.yaml
- https://docs.gocd.org/current/configuration/dev_authentication.html
---

# gocd-unauth-dashboard: GoCd Unauth Dashboard

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IS2xp1OcHEHGlQxOifXx_8MgHZYsM7yPPpuoFRFT3dZroQOaxXX83DSRie26PKcmGw5irsuug3SgmQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gocd
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

GoCd Dashboard is exposed.

## PoC

```yaml
id: gocd-unauth-dashboard

info:
  name: GoCd Unauth Dashboard
  author: dhiyaneshDk
  severity: medium
  description: GoCd Dashboard is exposed.
  classification:
    cpe: cpe:2.3:a:thoughtworks:gocd:*:*:*:*:*:*:*:*
  metadata:
    max-request: 1
    vendor: thoughtworks
    product: gocd
    shodan-query: http.title:"Create a pipeline - Go" html:"GoCD Version"
  tags: go,gocd,unauth,misconfig,vuln,discovery

http:
  - method: GET
    path:
      - '{{BaseURL}}/go/admin/pipelines/create?group=defaultGroup'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '<title>Create a pipeline - Go</title>'

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100fa551d88f5efbd68b4573be0d417f5996e4e7c0ee85bd907849f5697a7eef30802205aad0b259a2ef1faced2b1bd4e2637638514a00c4587ab5640a33fee7966c918:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gocd-unauth-dashboard-gocd-unauth-dashboard.yaml`](../../pocs/2025/2025_gocd-unauth-dashboard-gocd-unauth-dashboard.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/gocd/gocd-unauth-dashboard.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/misconfiguration/gocd/gocd-unauth-dashboard.yaml
- https://censys.com/blog/gocd-unauthenticated-takeover
- https://x.com/dhiyaneshdk/status/1456635009830252552
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/gocd-unauth-dashboard.yaml
- https://docs.gocd.org/current/configuration/dev_authentication.html
