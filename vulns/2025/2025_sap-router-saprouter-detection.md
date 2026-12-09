---
title: 'sap-router: SAPRouter Detection'
cve: ''
severity: 低危
type: ''
vendor: ''
product: SAPRouter
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/sap-router.yaml
biupoc_url: https://poc.biu.life/ti/7SCj4HgLruat0nCh88z9YdgSZEyDG-LbOmi_P_AmyDyKQn8WJnAzgGVNkhU1stgW8ei9
references:
- https://www.tenable.com/plugins/nessus/72262
- https://support.sap.com/en/tools/connectivity-tools/saprouter.html
- https://onapsis.com/blog/securing-saprouter-how-to-get-more-protection/
- https://chinnidiwakar.gitbook.io/githubimport/pentesting/3299-pentesting-saprouter
- https://hacktricks.wiki/en/network-services-pentesting/3299-pentesting-saprouter.html
- https://www.whizlabs.com/blog/what-is-saprouter/
- https://sec-consult.com/vulnerability-lab/advisory/improper-access-control-in-sap-saprouter/
- https://github.com/randomstr1ng/nuclei-sap-templates
- https://smartersec.com/saprouter/
- https://support.sap.com/en/tools/connectivity-tools/saprouter/install-saprouter.html
---

# sap-router: SAPRouter Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7SCj4HgLruat0nCh88z9YdgSZEyDG-LbOmi_P_AmyDyKQn8WJnAzgGVNkhU1stgW8ei9) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：SAPRouter
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SAProuter is a software application that provides a remote connection between our customer's network and SAP.fofa: protocol="sap-router"

## PoC

```yaml
id: sap-router

info:
  name: SAPRouter Detection
  author: randomstr1ng
  severity: info
  tags: network,sap
  description: |
    SAProuter is a software application that provides a remote connection between our customer's network and SAP.
    fofa: protocol="sap-router"

set:
  hostname: request.url.host
  host: request.url.domain
rules:
  r0:
    request:
      type: tcp
      host: "{{hostname}}"
      data: "57484f415245594f553f0a"
      data-type: hex
      read-size: 1024
    expression: response.raw.bcontains(b'SAProuter')
  r1:
    request:
      type: tcp
      host: "{{host}}:3299"
      data: "57484f415245594f553f0a"
      data-type: hex
      read-size: 1024
    expression: response.raw.bcontains(b'SAProuter')
expression: r0() || r1()
```

独立文件：[`pocs/2025/2025_sap-router-saprouter-detection.yaml`](../../pocs/2025/2025_sap-router-saprouter-detection.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/sap-router.yaml
- https://www.tenable.com/plugins/nessus/72262
- https://support.sap.com/en/tools/connectivity-tools/saprouter.html
- https://onapsis.com/blog/securing-saprouter-how-to-get-more-protection/
- https://chinnidiwakar.gitbook.io/githubimport/pentesting/3299-pentesting-saprouter
- https://hacktricks.wiki/en/network-services-pentesting/3299-pentesting-saprouter.html
- https://www.whizlabs.com/blog/what-is-saprouter/
- https://sec-consult.com/vulnerability-lab/advisory/improper-access-control-in-sap-saprouter/
- https://github.com/randomstr1ng/nuclei-sap-templates
- https://smartersec.com/saprouter/
- https://support.sap.com/en/tools/connectivity-tools/saprouter/install-saprouter.html
