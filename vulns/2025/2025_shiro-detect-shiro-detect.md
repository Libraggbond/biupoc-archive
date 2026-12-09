---
title: 'shiro-detect: Shiro Detect'
cve: ''
severity: 低危
type: ''
vendor: apache
product: shiro detect
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/shiro-detect.yaml
biupoc_url: https://poc.biu.life/ti/N8rkiSc8fMc9ma2s8Ov_yCAJTiOVi0eBex0ZXMvOQMqtCBdWsRVnvNLhYV4
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/shiro-detect.yaml
- https://github.com/zan8in/shiro
- https://www.tenable.com/plugins/nessus/159843
- https://github.com/projectdiscovery/nuclei-templates/issues/8243
- https://s4e.io/tools/shiro-deserialization-vulnerability-scanner
- https://shiro.apache.org/
- https://www.tenable.com/plugins/nessus/159207
- https://www.invicti.com/web-application-vulnerabilities/apache-shiro-deserialization-rce
---

# shiro-detect: Shiro Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/N8rkiSc8fMc9ma2s8Ov_yCAJTiOVi0eBex0ZXMvOQMqtCBdWsRVnvNLhYV4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：shiro detect
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

fofa: app="APACHE-Shiro"

## PoC

```yaml
id: shiro-detect

info:
  name: Shiro Detect
  author: zan8in
  severity: info
  verified: true
  description: |-
    fofa: app="APACHE-Shiro"
  tags: shiro,detect
  created: 2023/07/01

set:
  randstr: randomLowercase(6)
rules:
  r0:
    request:
      method: GET
      path: /
      follow_redirects: true
      headers:
        cookie: JSESSIONID={{randstr}};rememberMe=123;
    expression: response.raw_header.bcontains(b'rememberMe=deleteMe')
  r1:
    request:
      method: GET
      path: /
      headers:
        cookie: JSESSIONID={{randstr}};rememberMe=123;
    expression: response.raw_header.bcontains(b'rememberMe=deleteMe')
expression: r0() || r1()
```

独立文件：[`pocs/2025/2025_shiro-detect-shiro-detect.yaml`](../../pocs/2025/2025_shiro-detect-shiro-detect.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/shiro-detect.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/shiro-detect.yaml
- https://github.com/zan8in/shiro
- https://www.tenable.com/plugins/nessus/159843
- https://github.com/projectdiscovery/nuclei-templates/issues/8243
- https://s4e.io/tools/shiro-deserialization-vulnerability-scanner
- https://shiro.apache.org/
- https://www.tenable.com/plugins/nessus/159207
- https://www.invicti.com/web-application-vulnerabilities/apache-shiro-deserialization-rce
