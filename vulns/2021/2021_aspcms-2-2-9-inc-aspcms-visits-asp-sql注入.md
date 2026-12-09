---
title: AspCMS 2.2.9 /inc/AspCms_Visits.asp-SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: AspCMS
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ITZtyg4Ggc9zxRBTm-qYJ1HZvk-IvVO9RwtwFqJVwKaE_MWY1QVhh8TZJcjkmvPivrAYXTmiJL8ZJDipudz_ROT3SAA
references:
- https://www.ddpoc.com/DVB-2021-819.html
---

# AspCMS 2.2.9 /inc/AspCms_Visits.asp-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ITZtyg4Ggc9zxRBTm-qYJ1HZvk-IvVO9RwtwFqJVwKaE_MWY1QVhh8TZJcjkmvPivrAYXTmiJL8ZJDipudz_ROT3SAA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：AspCMS
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】AspCMS 【涉及版本】2.2.9 【漏洞描述】该系统/inc/AspCms_Visits.asp文件中第6行将ContentID直接拼接到了注入语句，导致sql注入漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-819.html
