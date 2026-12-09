---
title: Hospital Management System SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: hospital_management_system_project
product: Hospital Management System
published: '2023-04-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7zq6YnfBGe7W2M32RJ1sS6HUDzb5eGyimYJLcuyNeKPysutGUt1vkz7QPk9DHuMfsQ0Ub815C_RMA2JnSnaTo-1UzA
references:
- https://www.ddpoc.com/DVB-2023-4031.html
---

# Hospital Management System SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7zq6YnfBGe7W2M32RJ1sS6HUDzb5eGyimYJLcuyNeKPysutGUt1vkz7QPk9DHuMfsQ0Ub815C_RMA2JnSnaTo-1UzA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：Hospital Management System
- **收录日期**：2023-04-21
- **PoC 状态**：Not yet public

## 描述

Hospital Management System v1.0 版本存在SQL注入漏洞，该漏洞源于登录页面上的Username 和 Password参数存在安全问题，攻击者利用该漏洞可以可以从数据库中读取敏感数据、修改数据库数据等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-4031.html
