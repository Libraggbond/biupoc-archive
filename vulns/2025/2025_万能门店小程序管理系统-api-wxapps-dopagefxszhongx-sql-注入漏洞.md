---
title: 万能门店小程序管理系统 /api/wxapps/dopagefxszhongx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 万能门店小程序管理系统
published: '2025-01-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GFeILoBlgX4TzSmFH0b2X4Ahu0dH8yFBdOYvc6Qe1uf-qxJxawSr525s_hlJxqG1vsAojDRpp9XqrAVD72RP5E0_7G-m8cmnUuQ5w_8rMjN_QYIZW62XeufsprSN_WL_vs5HdN7ofrDQ
references:
- https://mrxn.net/jswz/api-wxapps-dopagefxszhongx-sqli.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://mrxn.net/record/202502
- https://mrxn.net/jswz/api-wxapps-dopagefxcount-sqli.html
- https://mrxn.net/jswz/api-wxapps-dopageduoproductsinfo-sqli.html
---

# 万能门店小程序管理系统 /api/wxapps/dopagefxszhongx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GFeILoBlgX4TzSmFH0b2X4Ahu0dH8yFBdOYvc6Qe1uf-qxJxawSr525s_hlJxqG1vsAojDRpp9XqrAVD72RP5E0_7G-m8cmnUuQ5w_8rMjN_QYIZW62XeufsprSN_WL_vs5HdN7ofrDQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：万能门店小程序管理系统
- **收录日期**：2025-01-10
- **PoC 状态**：Not yet public

## 描述

万能门店小程序管理系统是一款用于管理门店小程序的系统，提供多种功能以满足门店的数字化需求。系统的 doPageGetFormList 接口存在 SQL 注入漏洞，攻击者可以通过构造恶意 SQL 语句，未经授权访问数据库，获取敏感信息或对数据库进行破坏。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/api-wxapps-dopagefxszhongx-sqli.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://mrxn.net/record/202502
- https://mrxn.net/jswz/api-wxapps-dopagefxcount-sqli.html
- https://mrxn.net/jswz/api-wxapps-dopageduoproductsinfo-sqli.html
