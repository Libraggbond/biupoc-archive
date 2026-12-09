---
title: 'tenda-panel: Tenda Panel'
cve: ''
severity: 低危
type: ''
vendor: ''
product: tendapanel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/tenda-panel.yaml
biupoc_url: https://poc.biu.life/ti/iagepz0sxJTTPZP5mV1hHUHx4j2JOKqoloDK8eDG44F9QX-oEiQxUZNwGA
references:
- https://www.tendacn.com/
- http://re.tenda.cn/
- https://github.com/latonita/tenda-reverse
- https://github.com/marc0u/tenda-wifi
- https://www.tendacn.com/us
- https://play.google.com/store/apps/details?id=com.tenda.router.app
- https://github.com/sakowicz/home-assistant-tenda-tracker
- https://router-network.com/tenda-router-login
---

# tenda-panel: Tenda Panel

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iagepz0sxJTTPZP5mV1hHUHx4j2JOKqoloDK8eDG44F9QX-oEiQxUZNwGA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：tendapanel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

A Tenda panel was detected.app="tenda-路由器"

## PoC

```yaml
id: tenda-panel

info:
  name: Tenda Panel
  author: doinb1517
  severity: info
  verified: true
  description: |-
    A Tenda panel was detected.
    app="tenda-路由器"
  reference:
    - https://www.tenda.com.cn/default.html
  tags: tenda,panel
  created: 2023/07/01

rules:
  r0:
    request:
      method: GET
      path: /login.html
      follow_redirects: true
    expression: |
      response.status == 200
      && 
      (response.body.bcontains(b"<title>Tenda 11N Wireless Router Login Screen</title>")
      ||
      response.body.bcontains(b"<title>Tenda | LOGIN</title>")
      ||
      response.body.bcontains(b"<title>Tenda | Login</title>")
      ||
      response.body.bcontains(b"<title>Tenda Wireless Router</title>")
      ||
      response.body.bcontains(b"<title>Tenda Wi-Fi</title>")
      ||
      response.body.bcontains(b"<title>腾达无线路由器</title>")
      ||
      response.body.bcontains(b"<title>Tenda|登录</title>")
      ||
      response.body.bcontains(b"<title>Tenda Web Master</title>"))
expression: r0()
```

独立文件：[`pocs/2025/2025_tenda-panel-tenda-panel.yaml`](../../pocs/2025/2025_tenda-panel-tenda-panel.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/tenda-panel.yaml
- https://www.tendacn.com/
- http://re.tenda.cn/
- https://github.com/latonita/tenda-reverse
- https://github.com/marc0u/tenda-wifi
- https://www.tendacn.com/us
- https://play.google.com/store/apps/details?id=com.tenda.router.app
- https://github.com/sakowicz/home-assistant-tenda-tracker
- https://router-network.com/tenda-router-login
