---
title: 'opengear-panel: Opengear Management Console Login Panel - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Opengear Panel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/opengear-panel.yaml
biupoc_url: https://poc.biu.life/ti/xMAsOD6-jKJ0eLXpFxHj-9K4OCWVz4Ar5DoBGMYqQYo8DQobtrSP-wF7Sm6Ndtw8ZbMb9PUq2UP0PPDvj_PBfG4IW9S3dJ0rIsj8oW_e4TY
references:
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/openedge-panel.yaml
- https://github.com/projectdiscovery/nuclei-templates/tree/main/http/exposed-panels
- https://opengear.com/
- http://opengear.com/download/sdt-connector/Opengear%20User%20Manual.pdf
- https://ftp.opengear.com/download/documentation/manual/current/ACM/Opengear%20User%20Manual.pdf
- https://portal.opengear.com/s/article/Opengearlocalconsoleportcablingandconfiguration661d1e3a16b4c
---

# opengear-panel: Opengear Management Console Login Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xMAsOD6-jKJ0eLXpFxHj-9K4OCWVz4Ar5DoBGMYqQYo8DQobtrSP-wF7Sm6Ndtw8ZbMb9PUq2UP0PPDvj_PBfG4IW9S3dJ0rIsj8oW_e4TY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Opengear Panel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The Opengear Management Console admin panel has been discovered.fofa: app="opengear-Management-Console"google: intitle:"Opengear Management Console"

## PoC

```yaml
id: opengear-panel

info:
  name: Opengear Management Console Login Panel - Detect
  author: ffffffff0x,daffainfo
  severity: info
  verified: true
  description: |-
    The Opengear Management Console admin panel has been discovered.
    fofa: app="opengear-Management-Console"
    google: intitle:"Opengear Management Console"
  reference:
    - https://opengear.com/
  tags: panel,opengear
  created: 2023/06/17

rules:
  r0:
    request:
      method: GET
      path: /
      follow_redirects: true
    expression: |
      response.status == 200 &&
      response.body.bcontains(b'<a href="http://www.Opengear.com" build="_new">&copy; Opengear') &&
      response.body.bcontains(b'Opengear Management Console</title>')
expression: r0()
```

独立文件：[`pocs/2025/2025_opengear-panel-opengear-management-console-login-panel-detect.yaml`](../../pocs/2025/2025_opengear-panel-opengear-management-console-login-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/opengear-panel.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/openedge-panel.yaml
- https://github.com/projectdiscovery/nuclei-templates/tree/main/http/exposed-panels
- https://opengear.com/
- http://opengear.com/download/sdt-connector/Opengear%20User%20Manual.pdf
- https://ftp.opengear.com/download/documentation/manual/current/ACM/Opengear%20User%20Manual.pdf
- https://portal.opengear.com/s/article/Opengearlocalconsoleportcablingandconfiguration661d1e3a16b4c
