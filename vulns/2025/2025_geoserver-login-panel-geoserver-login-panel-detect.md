---
title: 'geoserver-login-panel: GeoServer Login Panel - Detect'
cve: ''
severity: 低危
type: ''
vendor: geoserver
product: GeoServer Login Panel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/geoserver-login-panel.yaml
biupoc_url: https://poc.biu.life/ti/_lxIU3sr4znJm7ZlBtqgvOGN-2Q1joP0glQPptO6NEy4c21GTbCnORyZHsSjf2l4afiBWpRhii1AfG1zjXjriAqAfz1m
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/geoserver-login-panel.yaml
---

# geoserver-login-panel: GeoServer Login Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_lxIU3sr4znJm7ZlBtqgvOGN-2Q1joP0glQPptO6NEy4c21GTbCnORyZHsSjf2l4afiBWpRhii1AfG1zjXjriAqAfz1m) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：GeoServer Login Panel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

GeoServer login panel was detected.shodan: title:"GeoServer"

## PoC

```yaml
id: geoserver-login-panel

info:
  name: GeoServer Login Panel - Detect
  author: ritikchaddha
  severity: info
  verified: true
  description: |-
    GeoServer login panel was detected.
    shodan: title:"GeoServer"
  tags: panel,geoserver
  created: 2023/06/14

rules:
  r0:
    request:
      method: GET
      path: /web
      follow_redirects: true
    expression: |
      response.status == 200 &&
      response.body.ibcontains(b"<title>GeoServer: Welcome</title>")
  r1:
    request:
      method: GET
      path: /geoserver/web/
    expression: |
      response.status == 200 &&
      response.body.ibcontains(b"<title>GeoServer: Welcome</title>")
expression: r0() || r1()
```

独立文件：[`pocs/2025/2025_geoserver-login-panel-geoserver-login-panel-detect.yaml`](../../pocs/2025/2025_geoserver-login-panel-geoserver-login-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/geoserver-login-panel.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/geoserver-login-panel.yaml
