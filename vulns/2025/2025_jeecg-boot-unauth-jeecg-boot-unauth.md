---
title: 'jeecg-boot-unauth: Jeecg Boot Unauth'
cve: ''
severity: 高危
type: ''
vendor: jeecg
product: jeecg boot
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/unauthorized/jeecg-boot-unauth.yaml
biupoc_url: https://poc.biu.life/ti/iKAonmklt9avCPukyyvJ0j880-3gNCpqUFZGStY_0nKqxOCZC7Lcire4U8vt9X6vquAnoys
references:
- https://github.com/SleepingBag945/dddd/releases
- https://github.com/SleepingBag945/dddd/blob/main/Update.md
- https://github.com/jeecgboot/JeecgBoot/issues/9614
- https://github.com/gobysec/CVE-2023-1454
- https://www.cvedetails.com/cve/CVE-2023-34660/
- https://nvd.nist.gov/vuln/detail/CVE-2025-14909
- https://github.com/jeecgboot/JeecgBoot/issues/9464
---

# jeecg-boot-unauth: Jeecg Boot Unauth

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iKAonmklt9avCPukyyvJ0j880-3gNCpqUFZGStY_0nKqxOCZC7Lcire4U8vt9X6vquAnoys) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：jeecg boot
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

fofa: title="Jeecg-Boot"

## PoC

```yaml
id: jeecg-boot-unauth

info:
  name: Jeecg Boot Unauth
  author: zan8in
  severity: high
  verified: true
  description: |-
    fofa: title="Jeecg-Boot"
  tags: jeecg,boot,unauth
  created: 2023/07/07

rules:
  r0:
    request:
      method: GET
      path: /jeecg-boot/
    expression: response.status == 200 && response.body.bcontains(b'<title>Swagger-Bootstrap-UI</title>')
  r1:
    request:
      method: GET
      path: /jeecg-boot/swagger-resources
    expression: |
      response.status == 200 && 
      response.body.bcontains(b'"name":') &&
      response.body.bcontains(b'"url":') &&
      response.body.bcontains(b'"swaggerVersion":') &&
      response.body.bcontains(b'"location":')
expression: r0() || r1()
```

独立文件：[`pocs/2025/2025_jeecg-boot-unauth-jeecg-boot-unauth.yaml`](../../pocs/2025/2025_jeecg-boot-unauth-jeecg-boot-unauth.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/unauthorized/jeecg-boot-unauth.yaml
- https://github.com/SleepingBag945/dddd/releases
- https://github.com/SleepingBag945/dddd/blob/main/Update.md
- https://github.com/jeecgboot/JeecgBoot/issues/9614
- https://github.com/gobysec/CVE-2023-1454
- https://www.cvedetails.com/cve/CVE-2023-34660/
- https://nvd.nist.gov/vuln/detail/CVE-2025-14909
- https://github.com/jeecgboot/JeecgBoot/issues/9464
