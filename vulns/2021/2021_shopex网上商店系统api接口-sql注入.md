---
title: ShopEx网上商店系统API接口-SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: SHOP++
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/U3K0YXD1QzQfuwF1J3ZXRnkcAGsqGAHyQkiXlqBPl-pLv_5nNENXsKkyCLDakdRVyN9NdVNzIxR93tVD_VIymowSEv_akQ
references:
- https://www.ddpoc.com/DVB-2021-1439.html
---

# ShopEx网上商店系统API接口-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/U3K0YXD1QzQfuwF1J3ZXRnkcAGsqGAHyQkiXlqBPl-pLv_5nNENXsKkyCLDakdRVyN9NdVNzIxR93tVD_VIymowSEv_akQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：SHOP++
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】ShopEX 【漏洞描述】 该应用API接口的get_spec_single函数对用户可控参数未作过滤，导致SQL注入漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1439.html
