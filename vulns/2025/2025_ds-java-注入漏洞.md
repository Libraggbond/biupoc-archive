---
title: DS-Java 注入漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: Java
published: '2025-04-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gHfaXVYE4CZZKbTW5cpw-mSnDTtt14pKjFqwQEWzg4w8wlWH5NWS837dg3SC
references:
- https://www.knowsafe.com/ti/info/0/995692
- https://cve.imfht.com/detail/CVE-2025-3842
- https://cve.imfht.com/product/DS-Java
- https://nvd.nist.gov/vuln/detail/CVE-2025-3842
- https://www.sentinelone.com/vulnerability-database/cve-2025-3842/
---

# DS-Java 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gHfaXVYE4CZZKbTW5cpw-mSnDTtt14pKjFqwQEWzg4w8wlWH5NWS837dg3SC) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：Java
- **收录日期**：2025-04-24
- **PoC 状态**：Not yet public

## 描述

DS-Java是sixteen个人开发者的一个基于SSH（Struts2+Spring+Hibernate）搭建的论坛系统。 DS-Java 1.0版本存在注入漏洞，该漏洞源于文件src/com/phn/action/FileUpload.java中uploadUserPic.action函数对fileUpload参数的操作导致代码注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.knowsafe.com/ti/info/0/995692
- https://cve.imfht.com/detail/CVE-2025-3842
- https://cve.imfht.com/product/DS-Java
- https://nvd.nist.gov/vuln/detail/CVE-2025-3842
- https://www.sentinelone.com/vulnerability-database/cve-2025-3842/
