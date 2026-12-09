---
title: 'manageengine-analytics: ZOHO ManageEngine Analytics Plus Panel - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: ZOHO ManageEngine Analytics Plus Panel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/manageengine-analytics.yaml
biupoc_url: https://poc.biu.life/ti/a7pPIzJek4NwQITlnQk0m0uvs0gLRonvXlBr2fyZpfpNvSNM_VawrY4uO8m5j410lPXkHnl82kGEd4Bu5HZmqRNpfHGorxpEcZGydQ-YBTU
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/zoho/manageengine-analytics.yaml
---

# manageengine-analytics: ZOHO ManageEngine Analytics Plus Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/a7pPIzJek4NwQITlnQk0m0uvs0gLRonvXlBr2fyZpfpNvSNM_VawrY4uO8m5j410lPXkHnl82kGEd4Bu5HZmqRNpfHGorxpEcZGydQ-YBTU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：ZOHO ManageEngine Analytics Plus Panel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

ZOHO ManageEngine analytics plus panel was detected.fofa: app="ZOHO-流量管理"

## PoC

```yaml
id: manageengine-analytics

info:
  name: ZOHO ManageEngine Analytics Plus Panel - Detect
  author: dhiyaneshDK
  severity: info
  verified: true
  description: |-
    ZOHO ManageEngine analytics plus panel was detected.
    fofa: app="ZOHO-流量管理"
  tags: panel,zoho,manageengine
  created: 2023/06/17

rules:
  r0:
    request:
      method: GET
      path: /iam/login
    expression: response.status == 200  && response.body.ibcontains(b'<title>ManageEngine Analytics Plus</title>')
expression: r0()
```

独立文件：[`pocs/2025/2025_manageengine-analytics-zoho-manageengine-analytics-plus-panel-detect.yaml`](../../pocs/2025/2025_manageengine-analytics-zoho-manageengine-analytics-plus-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/manageengine-analytics.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/zoho/manageengine-analytics.yaml
