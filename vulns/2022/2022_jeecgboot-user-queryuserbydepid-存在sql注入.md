---
title: JeecgBoot /user/queryUserByDepId 存在SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: jeecg
product: Jeecg
published: '2022-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SZadYpmGjfwHiE4PhAypDfMaxH-BkKf9EiBaA-OSHF33iObU8l4fZDJdn3MamCCtS-clktDvcdG9oKlcj-y1mrvoV-yaz1uD
references:
- https://github.com/jeecgboot/JeecgBoot/issues/3347
- https://cve.imfht.com/detail/CVE-2022-22880
- https://github.com/advisories/GHSA-vh2r-x97c-2vpr
- https://github.com/trickest/cve/blob/main/2022/CVE-2022-22880.md
---

# JeecgBoot /user/queryUserByDepId 存在SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SZadYpmGjfwHiE4PhAypDfMaxH-BkKf9EiBaA-OSHF33iObU8l4fZDJdn3MamCCtS-clktDvcdG9oKlcj-y1mrvoV-yaz1uD) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Jeecg
- **收录日期**：2022-02-22
- **PoC 状态**：Not yet public

## 描述

JeecgBoot 是JeecgBoot社区的一款基于代码生成器的低代码平台。 JeecgBoot v3.0版本存在SQL注入漏洞，攻击者可利用该漏洞通过/jeecg-boot/sys/user/queryUserByDepId执行SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/jeecgboot/JeecgBoot/issues/3347
- https://cve.imfht.com/detail/CVE-2022-22880
- https://github.com/advisories/GHSA-vh2r-x97c-2vpr
- https://github.com/trickest/cve/blob/main/2022/CVE-2022-22880.md
