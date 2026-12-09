---
title: 宏景人力资源信息管理系统 codesettree 接口 SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 宏景
product: 宏景人力资源信息管理系统
published: '2023-08-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/X1t3CxTizRbKBh5wXuHd4_mFUfh9nUOdjZVBZypuNCKy3Sb_SeiKf9rhe6o1x7L9zlpwKg1kMB_oH5vOCAGUjzIhG6HiHRryOAsKAYzfU-Cr7Jl04IVqjQTw8KSGcKw1shzE
references:
- https://gobysec.net/updates#Hjsoft
---

# 宏景人力资源信息管理系统 codesettree 接口 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/X1t3CxTizRbKBh5wXuHd4_mFUfh9nUOdjZVBZypuNCKy3Sb_SeiKf9rhe6o1x7L9zlpwKg1kMB_oH5vOCAGUjzIhG6HiHRryOAsKAYzfU-Cr7Jl04IVqjQTw8KSGcKw1shzE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：宏景人力资源信息管理系统
- **收录日期**：2023-08-11
- **PoC 状态**：Not yet public

## 描述

宏景HCM是一款全面的人力资源管理软件产品，旨在帮助企业提高人力资源管理效率和员工体验，实现人力资源数字化转型。攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Hjsoft
