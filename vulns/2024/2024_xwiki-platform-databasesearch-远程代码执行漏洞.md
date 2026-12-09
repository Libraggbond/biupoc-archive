---
title: XWiki Platform DatabaseSearch 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: xwiki
product: XWiki
published: '2024-04-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jyfxRqLTQjZ73m4GWl4s-x6DX0og6DpSgMS0DQ7d8axHk3Z7blsknJTXirAviD_tjRNR7bTnuUwl_IGy3Ewr0BTT_AKWqap98-8w_KSv_-AK
references:
- https://stack.chaitin.com/vuldb/detail/69e70cc9-2f64-4ed5-906d-be608c4bcf03
---

# XWiki Platform DatabaseSearch 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jyfxRqLTQjZ73m4GWl4s-x6DX0og6DpSgMS0DQ7d8axHk3Z7blsknJTXirAviD_tjRNR7bTnuUwl_IGy3Ewr0BTT_AKWqap98-8w_KSv_-AK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：XWiki
- **收录日期**：2024-04-12
- **PoC 状态**：Not yet public

## 描述

XWiki Platform是XWiki基金会的一套用于创建Web协作应用程序的Wiki平台。 XWiki Platform 存在安全漏洞，该漏洞源于 XWiki 的数据库搜索允许通过搜索文本远程执行代码。这允许公共 wiki 的任何访问者或封闭 wiki 的用户远程执行代码，因为默认情况下所有用户都可以访问数据库搜索。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/69e70cc9-2f64-4ed5-906d-be608c4bcf03
