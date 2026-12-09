---
title: 宏景eHR getSdutyTree SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,HW-2024
vendor: 宏景
product: 宏景eHR
published: '2024-07-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sWMEmkipEWiipXEnzn32gPJKsFcWK6prNbIAbTPZWVh7YwFmnxY1sQ129EIf3FUoMavSqpP4JJHlypFVi1B6fMx5
references:
- https://gobysec.net/updates#HJ-eHR
---

# 宏景eHR getSdutyTree SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sWMEmkipEWiipXEnzn32gPJKsFcWK6prNbIAbTPZWVh7YwFmnxY1sQ129EIf3FUoMavSqpP4JJHlypFVi1B6fMx5) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,HW-2024
- **影响产品**：宏景eHR
- **收录日期**：2024-07-31
- **PoC 状态**：Not yet public

## 描述

宏景eHR是由北京宏景世纪软件股份有限公司开发的一款人力资源管理软件该漏洞源于/servlet/sduty/getSdutyTree中的codeitemid参数没有严格过滤导致sql注入，攻击者可以利用这个漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#HJ-eHR
