---
title: 'sap-icm-admin: SAP ICM Admin Web Interface'
cve: ''
severity: 低危
type: ''
vendor: ''
product: sap-icm-admin
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/sap-icm-admin.yaml
biupoc_url: https://poc.biu.life/ti/9O-Ym-G0MFboAwZexArWYkdfgT-vfAicKsLVYCjJvbfdq_o1H3wgp4AsbrFvuTeR_ITzu6ZQHebMUD4i12mN
references:
- https://help.sap.com/doc/saphelp_nw73ehp1/7.31.19/en-US/4b/c1cd5cfb0050e9e10000000a15822b/content.htm
- https://s4e.io/tools/sap-icm-admin-web-interface-security-misconfiguration-scanner
- https://securitybridge.com/sap-vulnerability/how-to-secure-the-sap-icm/
- https://help.sap.com/doc/saphelp_nw74/7.4.16/en-US/33/ec0f6819bd4ee2a76fe86ea73c490a/content.htm
- https://www.saptechnicalguru.com/information-disclosure-sap-web-administration-interface/
- https://community.sap.com/t5/additional-blog-posts-by-members/web-admin-interface-icm-amp-web-dispatcher-monitoring/ba-p/12907998
- https://help.sap.com/doc/saphelp_nw73ehp1/7.31.19/en-US/48/80f7f674973ff6e10000000a42189c/content.htm
- https://itsiti.com/icm-http-admin/
- https://userapps.support.sap.com/sap/support/knowledge/en/3454950
- https://help.sap.com/doc/saphelp_nw74/7.4.16/en-US/48/80c48a109a1b5ae10000000a42189c/content.htm
---

# sap-icm-admin: SAP ICM Admin Web Interface

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9O-Ym-G0MFboAwZexArWYkdfgT-vfAicKsLVYCjJvbfdq_o1H3wgp4AsbrFvuTeR_ITzu6ZQHebMUD4i12mN) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：sap-icm-admin
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The SAP ICM (Internet Communication Manager) admin monitor interface is often set to public and can be accessed without authentication. The interface discloses version information about the underlying operating system, a brief SAP patch level overview, running services including their corresponding ports and more.

## PoC

```yaml
id: sap-icm-admin

info:
  name: SAP ICM Admin Web Interface
  author: t3l3machus
  severity: info
  description: |-
    The SAP ICM (Internet Communication Manager) admin monitor interface is often set to public and can be accessed without authentication. The interface discloses version information about the underlying operating system, a brief SAP patch level overview, running services including their corresponding ports and more.
  reference:
    - https://www.saptechnicalguru.com/information-disclosure-sap-web-administration-interface/
  tags: sap,misconfig,admin,dashboard
  created: 2024/04/15

rules:
  r0:
    request:
      method: GET
      path: /sap/admin/public/index.html
    expression: response.status == 200 && response.body.ibcontains(b'<title>Administration</title>')
  r1:
    request:
      method: GET
      path: /sap/admin/public/session_logon.html
    expression: response.status == 200 && response.body.ibcontains(b'<TITLE>ICM Administration</TITLE>')
expression: r0() || r1()
```

独立文件：[`pocs/2025/2025_sap-icm-admin-sap-icm-admin-web-interface.yaml`](../../pocs/2025/2025_sap-icm-admin-sap-icm-admin-web-interface.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/sap-icm-admin.yaml
- https://help.sap.com/doc/saphelp_nw73ehp1/7.31.19/en-US/4b/c1cd5cfb0050e9e10000000a15822b/content.htm
- https://s4e.io/tools/sap-icm-admin-web-interface-security-misconfiguration-scanner
- https://securitybridge.com/sap-vulnerability/how-to-secure-the-sap-icm/
- https://help.sap.com/doc/saphelp_nw74/7.4.16/en-US/33/ec0f6819bd4ee2a76fe86ea73c490a/content.htm
- https://www.saptechnicalguru.com/information-disclosure-sap-web-administration-interface/
- https://community.sap.com/t5/additional-blog-posts-by-members/web-admin-interface-icm-amp-web-dispatcher-monitoring/ba-p/12907998
- https://help.sap.com/doc/saphelp_nw73ehp1/7.31.19/en-US/48/80f7f674973ff6e10000000a42189c/content.htm
- https://itsiti.com/icm-http-admin/
- https://userapps.support.sap.com/sap/support/knowledge/en/3454950
- https://help.sap.com/doc/saphelp_nw74/7.4.16/en-US/48/80c48a109a1b5ae10000000a42189c/content.htm
