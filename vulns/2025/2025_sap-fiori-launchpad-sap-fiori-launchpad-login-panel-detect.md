---
title: 'sap-fiori-launchpad: SAP Fiori Launchpad Login Panel - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: SAP Fiori Launchpad
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/sap-fiori-launchpad.yaml
biupoc_url: https://poc.biu.life/ti/GfDx_XBffIJENcvMKm29Atq9Z4Ga1sM1rNS-EK_HhSU0SKAKg2F38VC86HF0oJPP_Dv9xjfDXEcjGRo-hPcT_69Mh1Gh5N1F7P2X3g
references:
- https://learning.sap.com/courses/ui-development-with-sap-fiori/understanding-the-sap-fiori-launchpad_d5c9eec8-ad89-4d9f-b754-0ae2f273ca7a
- https://pathlock.com/blog/sap-fiori/sap-fiori-launchpad/
- https://community.sap.com/t5/technology-q-a/logon-screen-not-showing-on-fiori-launchpad/qaq-p/10880617
- https://help.sap.com/doc/289ec1eb1a9b4efab8cb1bf60f6f8e03/202210.latest/en-US/bde12a271f0647e799b338574cda0808.pdf
- https://community.sap.com/t5/technology-blog-posts-by-members/how-to-customize-the-fiori-launchpad-logon-screen/ba-p/13525633
- https://userapps.support.sap.com/sap/support/knowledge/en/3146397
- https://www.sap.com/design-system/fiori-design-web/v1-71/foundations/integration-and-services/sap-fiori-launchpad/launchpad
- https://learning.sap.com/courses/administrating-sap-s-4hana-cloud-public-edition/accessing-sap-fiori-launchpad
- https://community.sap.com/t5/technology-blog-posts-by-members/fiori-launchpad-logging-and-tracing/ba-p/13499389
---

# sap-fiori-launchpad: SAP Fiori Launchpad Login Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GfDx_XBffIJENcvMKm29Atq9Z4Ga1sM1rNS-EK_HhSU0SKAKg2F38VC86HF0oJPP_Dv9xjfDXEcjGRo-hPcT_69Mh1Gh5N1F7P2X3g) ｜ 归档时间：2026-12-09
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
id: sap-fiori-launchpad

info:
  name: SAP Fiori Launchpad Login Panel - Detect
  author: DhiyaneshDk
  severity: info
  description: |-
    Fiori Launchpad login panel was detected.
  reference:
    - https://www.exploit-db.com/ghdb/7941
  tags: sap,fiori,edb,panel
  created: 2024/04/15

rules:
  r0:
    request:
      method: GET
      path: /sap/bc/ui5_ui5/ui2/ushell/shells/abap/FioriLaunchpad.html
    expression: |
      response.status == 200 &&
      (response.body.bcontains(b'<title>登录</title>') || response.body.bcontains(b'<title>Logon</title>')) &&
      response.body.bcontains(b'SAP SE') &&
      response.headers['content-type'].contains("text/html")
expression: r0()
```

独立文件：[`pocs/2025/2025_sap-fiori-launchpad-sap-fiori-launchpad-login-panel-detect.yaml`](../../pocs/2025/2025_sap-fiori-launchpad-sap-fiori-launchpad-login-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/sap-fiori-launchpad.yaml
- https://learning.sap.com/courses/ui-development-with-sap-fiori/understanding-the-sap-fiori-launchpad_d5c9eec8-ad89-4d9f-b754-0ae2f273ca7a
- https://pathlock.com/blog/sap-fiori/sap-fiori-launchpad/
- https://community.sap.com/t5/technology-q-a/logon-screen-not-showing-on-fiori-launchpad/qaq-p/10880617
- https://help.sap.com/doc/289ec1eb1a9b4efab8cb1bf60f6f8e03/202210.latest/en-US/bde12a271f0647e799b338574cda0808.pdf
- https://community.sap.com/t5/technology-blog-posts-by-members/how-to-customize-the-fiori-launchpad-logon-screen/ba-p/13525633
- https://userapps.support.sap.com/sap/support/knowledge/en/3146397
- https://www.sap.com/design-system/fiori-design-web/v1-71/foundations/integration-and-services/sap-fiori-launchpad/launchpad
- https://learning.sap.com/courses/administrating-sap-s-4hana-cloud-public-edition/accessing-sap-fiori-launchpad
- https://community.sap.com/t5/technology-blog-posts-by-members/fiori-launchpad-logging-and-tracing/ba-p/13499389
