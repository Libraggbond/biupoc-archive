---
title: 'sap-netweaver-portal: SAP NetWeaver Portal - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: SAP NetWeaver Portal
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/sap-netweaver-portal.yaml
biupoc_url: https://poc.biu.life/ti/Mh9c2lC0-pMc0OmsEW9wYrAzXZHbr-pBu-S_lSWiEzvaBOeXeFjevJQHerOQSuy0D1CD2HAZSYMWNIrmOaOl1GZ04Rk
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/sap-netweaver-portal.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/workflows/sap-netweaver-workflow.yaml
- https://cloud.projectdiscovery.io/library/sap-netweaver-backdoor
- https://github.com/projectdiscovery/nuclei-templates/tree/main/http/technologies/sap
---

# sap-netweaver-portal: SAP NetWeaver Portal - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Mh9c2lC0-pMc0OmsEW9wYrAzXZHbr-pBu-S_lSWiEzvaBOeXeFjevJQHerOQSuy0D1CD2HAZSYMWNIrmOaOl1GZ04Rk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：SAP NetWeaver Portal
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SAP NetWeaver Portal login has been detected. Note that NetWeaver has multiple default passwords as listed in the references.

## PoC

```yaml
id: sap-netweaver-portal

info:
  name: SAP NetWeaver Portal - Detect
  author: organiccrap
  severity: info
  description: |-
    SAP NetWeaver Portal login has been detected. Note that NetWeaver has multiple default passwords as listed in the references.
  reference:
    - https://www.sap.com/products/technology-platform/netweaver.html
    - https://www.cisoplatform.com/profiles/blogs/sap-netweaver-abap-security-configuration-part-2-default
  tags: panel,sap
  created: 2024/04/15

rules:
  r0:
    request:
      method: GET
      path: /irj/portal
    expression: response.status == 200 && response.body.bcontains(b'<title>SAP&#x20;NetWeaver&#x20;Portal</title>')
expression: r0()
```

独立文件：[`pocs/2025/2025_sap-netweaver-portal-sap-netweaver-portal-detect.yaml`](../../pocs/2025/2025_sap-netweaver-portal-sap-netweaver-portal-detect.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/sap-netweaver-portal.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/sap-netweaver-portal.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/workflows/sap-netweaver-workflow.yaml
- https://cloud.projectdiscovery.io/library/sap-netweaver-backdoor
- https://github.com/projectdiscovery/nuclei-templates/tree/main/http/technologies/sap
