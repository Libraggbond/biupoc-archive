---
title: ERPNext frappe.model.db_query.get_list 文件 filters 参数 SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: frappe
product: ERPNext
published: '2023-10-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/s-y6xOhrTJQqOePNfOUcKx92CjHNb7MEjnMraX1RsXzimdIc852Ospckd0uH_30AZ8LZclflpcwMtTaW1-TBpnRG36V5N7ZyBwOV-k2w-vwVZhlrDJakZewnWxkT_RFYDx5cEKOt0Bs
references:
- https://gobysec.net/updates#ERPNext
---

# ERPNext frappe.model.db_query.get_list 文件 filters 参数 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/s-y6xOhrTJQqOePNfOUcKx92CjHNb7MEjnMraX1RsXzimdIc852Ospckd0uH_30AZ8LZclflpcwMtTaW1-TBpnRG36V5N7ZyBwOV-k2w-vwVZhlrDJakZewnWxkT_RFYDx5cEKOt0Bs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：ERPNext
- **收录日期**：2023-10-12
- **PoC 状态**：Not yet public

## 描述

ERPNext 是一套开源的企业资源计划系统。ERPNext frappe.model.db_query.get_list 文件 filters 参数存在 SQL 注入漏洞，攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#ERPNext
