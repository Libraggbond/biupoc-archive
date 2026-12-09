---
title: 金和OA /c6/Jhsoft.Web.addmenu/AccountSecuityForPhone.aspx/ SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,盲注
vendor: 金和
product: 金和OA
published: '2025-11-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/g1hpdDcxaCHnckFDNebjawrWAuL32FQYfrQFzsB3zobPcYqHGT78jc6l_itpHbWIyIr8awNKIJwGVSsNRPir_bi3jIOQ0dT7SNWt5he93oec4Udh28BD-cQ4ywRUlRqB6HCqHFer
references:
- https://mrxn.net/jswz/jhsoft-addmenu-AccountSecuityForPhone-sqli.html
---

# 金和OA /c6/Jhsoft.Web.addmenu/AccountSecuityForPhone.aspx/ SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/g1hpdDcxaCHnckFDNebjawrWAuL32FQYfrQFzsB3zobPcYqHGT78jc6l_itpHbWIyIr8awNKIJwGVSsNRPir_bi3jIOQ0dT7SNWt5he93oec4Udh28BD-cQ4ywRUlRqB6HCqHFer) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,盲注
- **影响产品**：金和OA
- **收录日期**：2025-11-03
- **PoC 状态**：Not yet public

## 描述

这是​​金和OA协同管理平台​​中的一个高危SQL注入漏洞，攻击者可通过AccountSecuityForPhone.aspx页面的txtUser参数实施时间盲注攻击，直接操作SQL Server数据库。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/jhsoft-addmenu-AccountSecuityForPhone-sqli.html
