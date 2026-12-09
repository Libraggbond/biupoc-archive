---
title: 'acrolinx-dashboard: Acrolinx Dashboard'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Acrolinx Dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/acrolinx-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/b5K0Djh2di4rQ6fEg_BUpL9zTx_By96GfexkhiEZPOe1-B2pikhzTv28wAo6KxFjiR4
references:
- https://www.acrolinx.com/
- https://support.acrolinx.com/hc/en-us/articles/10211140486418-Admin-Intro-to-The-Acrolinx-Dashboard
- https://acrolinx.cc.au.dk/
- https://www.acrolinx.com/content-analytics/
- https://support.markup.ai/hc/en-us/sections/10210734039826-Analytics-Dashboards
- https://support.markup.ai/hc/en-us/articles/10210735951634-Content-Analysis-Dashboard
- https://www.acrolinx.com/analytics-and-reporting/
- https://s4e.io/tools/acrolinx-dashboard-panel-detection-scanner
- https://github.com/acrolinx/platform-api
- https://docs.scandio.com/acrolinx-connector/use-the-acrolinx-status-dashboard
---

# acrolinx-dashboard: Acrolinx Dashboard

> 数据来源：[BiuPoC](https://poc.biu.life/ti/b5K0Djh2di4rQ6fEg_BUpL9zTx_By96GfexkhiEZPOe1-B2pikhzTv28wAo6KxFjiR4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Acrolinx Dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

An Acrolinx Analytics dashboard was detected.fofa: title=="Acrolinx Dashboard"shodan: http.title:"Acrolinx Dashboard"google: inurl:"Acrolinx Dashboard"

## PoC

```yaml
id: acrolinx-dashboard

info:
  name: Acrolinx Dashboard
  author: ffffffff0x
  severity: info
  verified: true
  description: |-
    An Acrolinx Analytics dashboard was detected.
    fofa: title=="Acrolinx Dashboard"
    shodan: http.title:"Acrolinx Dashboard"
    google: inurl:"Acrolinx Dashboard"
  reference:
    - https://docs.acrolinx.com/coreplatform/latest/en/analytics/acrolinx-analytics-dashboards
  tags: acrolinx,panel
  created: 2023/06/17

rules:
  r0:
    request:
      method: GET
      path: /dashboard.html
    expression: |
      response.status == 200 &&
      (response.body.ibcontains(b'<title>Acrolinx Dashboard</title>') ||
      response.body.ibcontains(b'Acrolinx</title>'))
expression: r0()
```

独立文件：[`pocs/2025/2025_acrolinx-dashboard-acrolinx-dashboard.yaml`](../../pocs/2025/2025_acrolinx-dashboard-acrolinx-dashboard.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/acrolinx-dashboard.yaml
- https://www.acrolinx.com/
- https://support.acrolinx.com/hc/en-us/articles/10211140486418-Admin-Intro-to-The-Acrolinx-Dashboard
- https://acrolinx.cc.au.dk/
- https://www.acrolinx.com/content-analytics/
- https://support.markup.ai/hc/en-us/sections/10210734039826-Analytics-Dashboards
- https://support.markup.ai/hc/en-us/articles/10210735951634-Content-Analysis-Dashboard
- https://www.acrolinx.com/analytics-and-reporting/
- https://s4e.io/tools/acrolinx-dashboard-panel-detection-scanner
- https://github.com/acrolinx/platform-api
- https://docs.scandio.com/acrolinx-connector/use-the-acrolinx-status-dashboard
