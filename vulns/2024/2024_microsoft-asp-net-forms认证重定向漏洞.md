---
title: Microsoft ASP.NET Forms认证重定向漏洞
cve: ''
severity: 中危
type: Info-Disclosure
vendor: microsoft
product: ASP.NET
published: '2024-05-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GehvSUD58hbEynq5Yt-ExCwVfRkuZDZHmyPgG1NG2I0oweOEtbm_AcMBcBzk_GI8AL4BFY4yzJOgemIuDZV5tpGFLf0plxY
references: []
---

# Microsoft ASP.NET Forms认证重定向漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GehvSUD58hbEynq5Yt-ExCwVfRkuZDZHmyPgG1NG2I0oweOEtbm_AcMBcBzk_GI8AL4BFY4yzJOgemIuDZV5tpGFLf0plxY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Info-Disclosure
- **影响产品**：ASP.NET
- **收录日期**：2024-05-23
- **PoC 状态**：Not yet public

## 描述

Microsoft .NET Framework某些版本中，ASP.NET子系统的Forms Authentication中存在重定向漏洞，从而允许远程攻击者将用户重定向到任意网站，并借助伪造的返回URL进行网络钓鱼攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
