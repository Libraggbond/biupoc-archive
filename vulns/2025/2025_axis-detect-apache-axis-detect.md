---
title: 'axis-detect: apache-axis-detect'
cve: ''
severity: 低危
type: ''
vendor: apache
product: axis-detect
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/axis-detect.yaml
biupoc_url: https://poc.biu.life/ti/73TTj7kJBgFHTR7soqlnBzUmNzYjeNBN3-6zsSi-5gQoEOOm3b-B4CFAGp_DCUs
references:
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/bugs.txt
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/all.txt
- https://www.tenable.com/plugins/nessus/46739
- https://axis.apache.org/axis2/java/core/
- https://axis.apache.org/axis/java/user-guide.html
- https://axis.apache.org/
- https://vulners.com/openvas/OPENVAS:1361412562310100813
- https://rhinosecuritylabs.com/application-security/cve-2019-0227-expired-domain-rce-apache-axis/
- https://help.axis.com/en-us/axis-os-vulnerability-scanner-guide
- https://axis.apache.org/axis2/java/core/docs/Axis2ArchitectureGuide.html
---

# axis-detect: apache-axis-detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/73TTj7kJBgFHTR7soqlnBzUmNzYjeNBN3-6zsSi-5gQoEOOm3b-B4CFAGp_DCUs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：axis-detect
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Axis and Axis2 detection

## PoC

```yaml
id: axis-detect

info:
  name: apache-axis-detect
  author: dogasantos
  severity: info
  verified: true
  description: |-
    Axis and Axis2 detection
  tags: axis,axis2,detect
  created: 2023/06/17

rules:
  r0:
    request:
      method: GET
      path: /axis2/
    expression: response.status == 200 && response.body.bcontains(b"Validate") && response.body.bcontains(b"Welcome") && response.body.bcontains(b"Axis") && response.body.bcontains(b"deployed") && response.body.bcontains(b"installation") && response.body.bcontains(b"Admin")
  r1:
    request:
      method: GET
      path: /axis/
    expression: response.status == 200 && response.body.bcontains(b"Validate") && response.body.bcontains(b"Welcome") && response.body.bcontains(b"Axis") && response.body.bcontains(b"deployed") && response.body.bcontains(b"installation") && response.body.bcontains(b"Admin")
expression: r0() || r1()
```

独立文件：[`pocs/2025/2025_axis-detect-apache-axis-detect.yaml`](../../pocs/2025/2025_axis-detect-apache-axis-detect.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/axis-detect.yaml
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/bugs.txt
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/all.txt
- https://www.tenable.com/plugins/nessus/46739
- https://axis.apache.org/axis2/java/core/
- https://axis.apache.org/axis/java/user-guide.html
- https://axis.apache.org/
- https://vulners.com/openvas/OPENVAS:1361412562310100813
- https://rhinosecuritylabs.com/application-security/cve-2019-0227-expired-domain-rce-apache-axis/
- https://help.axis.com/en-us/axis-os-vulnerability-scanner-guide
- https://axis.apache.org/axis2/java/core/docs/Axis2ArchitectureGuide.html
