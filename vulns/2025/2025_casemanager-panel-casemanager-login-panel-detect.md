---
title: 'casemanager-panel: CaseManager Login Panel - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: CaseManager
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/casemanager-panel.yaml
biupoc_url: https://poc.biu.life/ti/kGAwA3nuDOkgU84HXTIluszszQsZm9tDkZpRCRxIBkqYzVANJJsJMPeJ3encSzk4W2DamuI8RBSSwO37U_MMX4qNtA
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/casemanager-panel.yaml
- https://github.com/projectdiscovery/nuclei-templates
---

# casemanager-panel: CaseManager Login Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kGAwA3nuDOkgU84HXTIluszszQsZm9tDkZpRCRxIBkqYzVANJJsJMPeJ3encSzk4W2DamuI8RBSSwO37U_MMX4qNtA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：CaseManager
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

CaseManager login panel was detected.fofa: title="CaseManager"

## PoC

```yaml
id: casemanager-panel

info:
  name: CaseManager Login Panel - Detect
  author: ffffffff0x
  severity: info
  verified: true
  description: |-
    CaseManager login panel was detected.
    fofa: title="CaseManager"
  tags: casemanager,panel
  created: 2023/06/17

rules:
  r0:
    request:
      method: GET
      path: /login
    expression: response.status == 200 && response.body.ibcontains(b'<title>CaseManager</title>')
expression: r0()
```

独立文件：[`pocs/2025/2025_casemanager-panel-casemanager-login-panel-detect.yaml`](../../pocs/2025/2025_casemanager-panel-casemanager-login-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/casemanager-panel.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/casemanager-panel.yaml
- https://github.com/projectdiscovery/nuclei-templates
