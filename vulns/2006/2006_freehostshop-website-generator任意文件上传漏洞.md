---
title: FreeHostShop Website Generator任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: SHOP++
published: '2006-02-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BNn1juMfzHNtKwBwLiIcDX8hh-6EBfLmkqU68cN3Gj76gVb9CKZiuK4Ct-nmuPl8XmyNYLHLedC4j3diA8wqay-JEV5fodLTLA4hXM0hvTN4
references:
- https://security.zone.ci/aliyun/ali_nonvd/292111.html
- https://zone.ci/aliyun/ali_nvd/235904.html
- https://nvd.nist.gov/vuln/detail/CVE-2006-0936
- https://cve.imfht.com/detail/CVE-2006-0936?lang=en
- https://github.com/advisories/GHSA-7m9f-4v5m-4qc7
- https://zone.ci/vulns/ys/310105.html
- https://avd.aliyun.com/product?prod=website_generator&page=-124
---

# FreeHostShop Website Generator任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BNn1juMfzHNtKwBwLiIcDX8hh-6EBfLmkqU68cN3Gj76gVb9CKZiuK4Ct-nmuPl8XmyNYLHLedC4j3diA8wqay-JEV5fodLTLA4hXM0hvTN4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：SHOP++
- **收录日期**：2006-02-28
- **PoC 状态**：Not yet public

## 描述

Free Host Shop Website Generator 3.3可使具有管理权限的远程认证用户借助formname参数(具有包含危险文件扩展名以及%00后缀的文件名)上传并执行任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://security.zone.ci/aliyun/ali_nonvd/292111.html
- https://zone.ci/aliyun/ali_nvd/235904.html
- https://nvd.nist.gov/vuln/detail/CVE-2006-0936
- https://cve.imfht.com/detail/CVE-2006-0936?lang=en
- https://github.com/advisories/GHSA-7m9f-4v5m-4qc7
- https://zone.ci/vulns/ys/310105.html
- https://avd.aliyun.com/product?prod=website_generator&page=-124
