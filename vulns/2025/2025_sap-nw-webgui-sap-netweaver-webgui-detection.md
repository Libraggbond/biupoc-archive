---
title: 'sap-nw-webgui: SAP NetWeaver WebGUI Detection'
cve: ''
severity: 低危
type: ''
vendor: ''
product: SAP NetWeaver WebGUI
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/sap-nw-webgui.yaml
biupoc_url: https://poc.biu.life/ti/nk3BmERAnkYhDRwwJVtB11dD16dxdVxI7nw8vGs4BGVa8hLDOaNgPMgRkkLW-Y-jWm-UuxLIacRy1IPJKJ4aX1hCvKX7
references:
- https://www.scribd.com/document/750003702/nykaa
- https://community.sap.com/t5/technology-blog-posts-by-members/how-to-configure-web-gui-for-sap/ba-p/13208789
- https://userapps.support.sap.com/sap/support/knowledge/en/2203575
- https://userapps.support.sap.com/sap/support/knowledge/en/3031743
- https://community.sap.com/t5/technology-blog-posts-by-sap/what-where-when-why-webgui/ba-p/13142292
- https://community.sap.com/t5/technology-blog-posts-by-members/webgui-its-best-practices/ba-p/13427398
- https://userapps.support.sap.com/sap/support/knowledge/en/1817693
- https://userapps.support.sap.com/sap/support/knowledge/en/2752513
- https://www.ssogen.com/sap-webgui-sso/
- https://community.sap.com/t5/technology-blog-posts-by-sap/webgui-in-a-sap-netweaver-7-50-kernel-7-45-system/ba-p/13177820
---

# sap-nw-webgui: SAP NetWeaver WebGUI Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nk3BmERAnkYhDRwwJVtB11dD16dxdVxI7nw8vGs4BGVa8hLDOaNgPMgRkkLW-Y-jWm-UuxLIacRy1IPJKJ4aX1hCvKX7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：SAP NetWeaver WebGUI
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detection of SAP NetWeaver ABAP Webserver WebGUI

## PoC

```yaml
id: sap-nw-webgui

info:
  name: SAP NetWeaver WebGUI Detection
  author: randomstr1ng
  severity: info
  description: |-
    Detection of SAP NetWeaver ABAP Webserver WebGUI
  tags: sap,webserver,tech
  created: 2024/04/15

rules:
  r0:
    request:
      method: GET
      path: /sap/bc/gui/sap/its/webgui
      follow_redirects: true
    expression: response.body.bcontains(b'<title>Logon</title>') || response.body.bcontains(b'sap-system-login')
expression: r0()
```

独立文件：[`pocs/2025/2025_sap-nw-webgui-sap-netweaver-webgui-detection.yaml`](../../pocs/2025/2025_sap-nw-webgui-sap-netweaver-webgui-detection.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/sap-nw-webgui.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://community.sap.com/t5/technology-blog-posts-by-members/how-to-configure-web-gui-for-sap/ba-p/13208789
- https://userapps.support.sap.com/sap/support/knowledge/en/2203575
- https://userapps.support.sap.com/sap/support/knowledge/en/3031743
- https://community.sap.com/t5/technology-blog-posts-by-sap/what-where-when-why-webgui/ba-p/13142292
- https://community.sap.com/t5/technology-blog-posts-by-members/webgui-its-best-practices/ba-p/13427398
- https://userapps.support.sap.com/sap/support/knowledge/en/1817693
- https://userapps.support.sap.com/sap/support/knowledge/en/2752513
- https://www.ssogen.com/sap-webgui-sso/
- https://community.sap.com/t5/technology-blog-posts-by-sap/webgui-in-a-sap-netweaver-7-50-kernel-7-45-system/ba-p/13177820
