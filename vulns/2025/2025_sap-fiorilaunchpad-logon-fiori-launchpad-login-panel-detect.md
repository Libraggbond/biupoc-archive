---
title: 'sap-fiorilaunchpad-logon: Fiori Launchpad Login Panel - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: SAP Fiori Launchpad
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/sap-fiorilaunchpad-logon.yaml
biupoc_url: https://poc.biu.life/ti/CewlbMS-78SkUf291frqoTRLDWHEcvkpAWM48VXneOOEmNLDmbT7IGBu5ueTrFCL7317CgKf-smOyL_9cHeHtZtt-erENN7kw3LVt-M
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/exposed-panels/fiorilaunchpad-logon.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.1.8
- https://www.scribd.com/document/750003702/nykaa
---

# sap-fiorilaunchpad-logon: Fiori Launchpad Login Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CewlbMS-78SkUf291frqoTRLDWHEcvkpAWM48VXneOOEmNLDmbT7IGBu5ueTrFCL7317CgKf-smOyL_9cHeHtZtt-erENN7kw3LVt-M) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：SAP Fiori Launchpad
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Fiori Launchpad login panel was detected.

## PoC

```yaml
id: sap-fiorilaunchpad-logon

info:
  name: Fiori Launchpad Login Panel - Detect
  author: dhiyaneshDK
  severity: info
  description: |-
    Fiori Launchpad login panel was detected.
  reference:
    - https://www.exploit-db.com/ghdb/6793
  tags: panel,edb,sap
  created: 2024/04/15

rules:
  r0:
    request:
      method: GET
      path: /sap/bc/ui5_ui5/ui2/ushell/shells/abap/FioriLaunchpad.html?saml2=disabled
    expression: |
      response.status == 200 && 
      (response.body.bcontains(b'<title>Logon</title>') || response.body.bcontains(b'<title>登录</title>')) && 
      response.body.bcontains(b'SAP SE')
expression: r0()
```

独立文件：[`pocs/2025/2025_sap-fiorilaunchpad-logon-fiori-launchpad-login-panel-detect.yaml`](../../pocs/2025/2025_sap-fiorilaunchpad-logon-fiori-launchpad-login-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/sap-fiorilaunchpad-logon.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/exposed-panels/fiorilaunchpad-logon.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.1.8
- https://www.scribd.com/document/750003702/nykaa
