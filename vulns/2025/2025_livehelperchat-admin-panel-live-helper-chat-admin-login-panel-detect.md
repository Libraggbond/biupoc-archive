---
title: 'livehelperchat-admin-panel: Live Helper Chat Admin Login Panel - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: livehelperchat
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/livehelperchat-admin-panel.yaml
biupoc_url: https://poc.biu.life/ti/l-1BRkZfzH9oeP83k1aUCwuDy8BPnLrUHixArpsHux6o2hqiBbjvjBOGepm_f4GzrnYTFZ7iJbFPJ4KATpZmtpr9MNcqQgDGyEvUDYuxKgO7Xs1v
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/livehelperchat-admin-panel.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://livehelperchat.com/site_admin/
- https://github.com/LiveHelperChat/livehelperchat
- https://doc.livehelperchat.com/
---

# livehelperchat-admin-panel: Live Helper Chat Admin Login Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/l-1BRkZfzH9oeP83k1aUCwuDy8BPnLrUHixArpsHux6o2hqiBbjvjBOGepm_f4GzrnYTFZ7iJbFPJ4KATpZmtpr9MNcqQgDGyEvUDYuxKgO7Xs1v) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：livehelperchat
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Live Helper Chat admin login panel was detected.shodan: title:"Live Helper Chat"fofa: title="Live Helper Chat"

## PoC

```yaml
id: livehelperchat-admin-panel

info:
  name: Live Helper Chat Admin Login Panel - Detect
  author: ritikchaddha
  severity: info
  verified: true
  description: |-
    Live Helper Chat admin login panel was detected.
    shodan: title:"Live Helper Chat"
    fofa: title="Live Helper Chat"
  tags: livehelperchat,panel
  created: 2023/06/17

rules:
  r0:
    request:
      method: GET
      path: /site_admin/user/login
    expression: |
      response.status == 200 &&
      response.body.bcontains(b'Live Helper Chat') &&
      response.body.bcontains(b'Please login')
expression: r0()
```

独立文件：[`pocs/2025/2025_livehelperchat-admin-panel-live-helper-chat-admin-login-panel-detect.yaml`](../../pocs/2025/2025_livehelperchat-admin-panel-live-helper-chat-admin-login-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/livehelperchat-admin-panel.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/livehelperchat-admin-panel.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://livehelperchat.com/site_admin/
- https://github.com/LiveHelperChat/livehelperchat
- https://doc.livehelperchat.com/
