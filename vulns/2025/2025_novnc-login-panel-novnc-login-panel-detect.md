---
title: 'novnc-login-panel: noVNC Login Panel - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: noVNC
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/novnc-login-panel.yaml
biupoc_url: https://poc.biu.life/ti/MvCyyP0rLmBNPOxysujmJ_m2NzCtqhiMubFtFeK6HTmPp1hQq2eQqxQaeEOs-8wx1YgoEeHxmOllfm8j7ETJAQ
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/novnc-login-panel.yaml
---

# novnc-login-panel: noVNC Login Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MvCyyP0rLmBNPOxysujmJ_m2NzCtqhiMubFtFeK6HTmPp1hQq2eQqxQaeEOs-8wx1YgoEeHxmOllfm8j7ETJAQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：noVNC
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

noVNC login panel was detected.fofa: title="noVNC"

## PoC

```yaml
id: novnc-login-panel

info:
  name: noVNC Login Panel - Detect
  author: tess
  severity: info
  verified: true
  description: |-
    noVNC login panel was detected.
    fofa: title="noVNC"
  tags: panel,novnc
  created: 2023/11/30

set:
  host: request.url.domain
rules:
  r0:
    request:
      method: GET
      path: /vnc.html
      follow_redirects: true
    expression: response.status == 200 && response.body.ibcontains(b'<title>noVNC</title>')
  r1:
    request:
      method: GET
      host: "{{host}}:6080"
      path: /vnc.html
      follow_redirects: true
    expression: response.status == 200 && response.body.ibcontains(b'<title>noVNC</title>')
expression: r0() || r1()
```

独立文件：[`pocs/2025/2025_novnc-login-panel-novnc-login-panel-detect.yaml`](../../pocs/2025/2025_novnc-login-panel-novnc-login-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/novnc-login-panel.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/novnc-login-panel.yaml
