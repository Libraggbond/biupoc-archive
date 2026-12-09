---
title: 'emessage-panel: Emessage Panel'
cve: ''
severity: 低危
type: ''
vendor: ''
product: emessage panel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/emessage-panel.yaml
biupoc_url: https://poc.biu.life/ti/egL-7d8fkcA1G4yMjXAfYbmN_bXy1rVTZWyhJVY30KiTnTCmsTrRiugai2PS-Q
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/emessage-panel.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/3363
- https://github.com/0xmaximus/final_freaking_nuclei_templates
---

# emessage-panel: Emessage Panel

> 数据来源：[BiuPoC](https://poc.biu.life/ti/egL-7d8fkcA1G4yMjXAfYbmN_bXy1rVTZWyhJVY30KiTnTCmsTrRiugai2PS-Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：emessage panel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

fofa: title="emessage"

## PoC

```yaml
id: emessage-panel

info:
  name: Emessage Panel
  author: ffffffff0x
  severity: info
  verified: true
  description: |-
    fofa: title="emessage"
  tags: emessage,panel
  created: 2025/05/15

rules:
  r0:
    request:
      method: GET
      path: /login.jsp
      follow_redirects: true
    expression: |
      response.status == 200 && "(?i)<title>emessage.*</title>".bmatches(bytes(response.body))
expression: r0()
```

独立文件：[`pocs/2025/2025_emessage-panel-emessage-panel.yaml`](../../pocs/2025/2025_emessage-panel-emessage-panel.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/emessage-panel.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/emessage-panel.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/3363
- https://github.com/0xmaximus/final_freaking_nuclei_templates
