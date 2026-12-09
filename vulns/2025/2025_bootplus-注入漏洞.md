---
title: bootplus 注入漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: bootplus
published: '2025-01-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NQZV6Y5BbJh8KFhr4Kl70ky33H_vGiGYi6r_dcK7evX0QoN8QtZlKBfDzuWRQw
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-0699
- https://github.com/advisories/GHSA-9m28-gm8r-8h2p
- https://nvd.nist.gov/vuln/detail/CVE-2025-0698
- https://vuldb.com/?id.293226
- https://blog.csdn.net/shelter1234567/article/details/147951478
- https://github.com/JoeyBling/bootplus/issues/11
- https://cn-sec.com/archives/3690894.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-0700
- https://www.cve.org/CVERecord?id=CVE-2025-0698
- https://github.com/JoeyBling/bootplus/issues/23
---

# bootplus 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NQZV6Y5BbJh8KFhr4Kl70ky33H_vGiGYi6r_dcK7evX0QoN8QtZlKBfDzuWRQw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：bootplus
- **收录日期**：2025-01-26
- **PoC 状态**：Not yet public

## 描述

bootplus是JoeyBling个人开发者的一个权限管理框架。 bootplus存在注入漏洞，该漏洞源于文件/admin/sys/menu/list的参数sort/order会导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-0699
- https://github.com/advisories/GHSA-9m28-gm8r-8h2p
- https://nvd.nist.gov/vuln/detail/CVE-2025-0698
- https://vuldb.com/?id.293226
- https://blog.csdn.net/shelter1234567/article/details/147951478
- https://github.com/JoeyBling/bootplus/issues/11
- https://cn-sec.com/archives/3690894.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-0700
- https://www.cve.org/CVERecord?id=CVE-2025-0698
- https://github.com/JoeyBling/bootplus/issues/23
