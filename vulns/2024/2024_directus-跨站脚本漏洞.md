---
title: Directus 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: monospace
product: Directus
published: '2024-08-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xxXzUWQPHHxatg1-nmtoE02Ydngpyj0Da1H-Fs1t7xyClFwGFNvMafB4vJKsyCiIdKpnDSDz
references: []
---

# Directus 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xxXzUWQPHHxatg1-nmtoE02Ydngpyj0Da1H-Fs1t7xyClFwGFNvMafB4vJKsyCiIdKpnDSDz) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Directus
- **收录日期**：2024-08-17
- **PoC 状态**：Not yet public

## 描述

Directus是Directus开源的一个实时 Api 和应用程序仪表板。用于管理 Sql 数据库内容。 Directus 10.13.0版本存在跨站脚本漏洞，该漏洞源于允许经过身份验证的外部攻击者在客户端上执行任意JavaScript，从而导致帐户接管。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
