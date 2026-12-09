---
title: 'gocron-panel: Gocron Panel - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Gocron Panel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/gocron-panel.yaml
biupoc_url: https://poc.biu.life/ti/AGDKxOw_i1d_8s94_9gTjsPjPYK8niiIC5ZVx7HSR85LxuNKRt9O9U8U-tBazw1o9IRs65s
references:
- https://raw.githubusercontent.com/projectdiscovery/nuclei-templates/main/http/exposed-panels/gocron-panel.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/gocron-panel.yaml
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/gocron-panel.yaml
---

# gocron-panel: Gocron Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AGDKxOw_i1d_8s94_9gTjsPjPYK8niiIC5ZVx7HSR85LxuNKRt9O9U8U-tBazw1o9IRs65s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Gocron Panel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Gocron panel was detected.fofa: app="gocron-定时任务系统"

## PoC

```yaml
id: gocron-panel

info:
  name: Gocron Panel - Detect
  author: ffffffff0x
  severity: info
  verified: true
  description: |-
    Gocron panel was detected.
    fofa: app="gocron-定时任务系统"
  tags: gocron,panel
  created: 2023/06/17

rules:
  r0:
    request:
      method: GET
      path: /
      follow_redirects: true
    expression: response.status == 200 && "<title>gocron - (.*)</title>".bmatches(response.body)
expression: r0()
```

独立文件：[`pocs/2025/2025_gocron-panel-gocron-panel-detect.yaml`](../../pocs/2025/2025_gocron-panel-gocron-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/gocron-panel.yaml
- https://raw.githubusercontent.com/projectdiscovery/nuclei-templates/main/http/exposed-panels/gocron-panel.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/gocron-panel.yaml
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/gocron-panel.yaml
