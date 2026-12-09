---
title: 'cas-login: CAS Login Panel'
cve: ''
severity: 低危
type: ''
vendor: ''
product: cas-login
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/cas-login.yaml
biupoc_url: https://poc.biu.life/ti/jzN5jJJbo4EN7DaFdSN1Ghvx60_CdhQtaBcXCkVsmiGpyjrFriAsWH1rwRE4QNE
references:
- https://github.com/apereo/cas
- https://apereo.github.io/cas/
- https://github.com/topics/cas-login
- https://github.com/apereo/cas-management
- https://app.crowdsec.net/cti/34.168.121.227
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/yangminxing/cas-custom-login-page
- https://github.com/casdoor/casdoor
- https://groups.google.com/g/simplesamlphp/c/z93qQChznro
- https://apereo.github.io/cas/7.2.x/ux/User-Interface-CustomFields.html
---

# cas-login: CAS Login Panel

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jzN5jJJbo4EN7DaFdSN1Ghvx60_CdhQtaBcXCkVsmiGpyjrFriAsWH1rwRE4QNE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：cas-login
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

shodan-query: http.title:'CAS - Central Authentication Service'

## PoC

```yaml
id: cas-login

info:
  name: CAS Login Panel
  author: pdteam
  severity: info
  verified: true
  description: |-
    shodan-query: http.title:'CAS - Central Authentication Service'
  reference:
    - https://github.com/apereo/cas
  tags: cas,login,detect
  created: 2023/06/17

rules:
  r0:
    request:
      method: GET
      path: /cas/login
      follow_redirects: true
    expression: response.status == 200 && response.body.bcontains(b'Central Authentication Service')
expression: r0()
```

独立文件：[`pocs/2025/2025_cas-login-cas-login-panel.yaml`](../../pocs/2025/2025_cas-login-cas-login-panel.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/cas-login.yaml
- https://github.com/apereo/cas
- https://apereo.github.io/cas/
- https://github.com/topics/cas-login
- https://github.com/apereo/cas-management
- https://app.crowdsec.net/cti/34.168.121.227
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/yangminxing/cas-custom-login-page
- https://github.com/casdoor/casdoor
- https://groups.google.com/g/simplesamlphp/c/z93qQChznro
- https://apereo.github.io/cas/7.2.x/ux/User-Interface-CustomFields.html
