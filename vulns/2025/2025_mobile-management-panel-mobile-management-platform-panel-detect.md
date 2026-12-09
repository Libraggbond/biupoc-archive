---
title: 'mobile-management-panel: Mobile Management Platform Panel - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: mobile management panel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/mobile-management-panel.yaml
biupoc_url: https://poc.biu.life/ti/MB4pfDM8hbo3x8DkCNVagd4NsclGzcxYUvsm8C0dAjJO89xBiW3WWRUgl2GIInAtpyD7sKJ0d2ruSIVb0lnn9FTN79ObbYKmTAID8cI
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/mobile-management-panel.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/mobile-management-panel.yaml
---

# mobile-management-panel: Mobile Management Platform Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MB4pfDM8hbo3x8DkCNVagd4NsclGzcxYUvsm8C0dAjJO89xBiW3WWRUgl2GIInAtpyD7sKJ0d2ruSIVb0lnn9FTN79ObbYKmTAID8cI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：mobile management panel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Mobile Management Platform panel was detected.fofa: title="移动管理平台-企业管理"

## PoC

```yaml
id: mobile-management-panel

info:
  name: Mobile Management Platform Panel - Detect
  author: ritikchaddha
  severity: info
  verified: true
  description: |-
    Mobile Management Platform panel was detected.
    fofa: title="移动管理平台-企业管理"
  tags: panel,mobile,management
  created: 2023/06/17

rules:
  r0:
    request:
      method: GET
      path: /
      follow_redirects: true
    expression: |
      response.status == 200 && 
      (response.body.bcontains(b'移动管理平台-企业管理') || 
      response.body.bcontains(b'Mobile management platform'))
expression: r0()
```

独立文件：[`pocs/2025/2025_mobile-management-panel-mobile-management-platform-panel-detect.yaml`](../../pocs/2025/2025_mobile-management-panel-mobile-management-platform-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/mobile-management-panel.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/mobile-management-panel.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/mobile-management-panel.yaml
