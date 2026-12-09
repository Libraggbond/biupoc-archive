---
title: 金慧综合管理信息系统 LoginBegin SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,HW-2024
vendor: ''
product: 金慧综合管理信息系统
published: '2024-07-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/z4b5AUptlFH6H_4oJvTd-QHKABXSRAQHaVNjGinmji-2griEvX_1FzOkg3JTHgxVEqX1Wts2UpRMWlVSZIYmwbU3wSBTjUIUu4mNREfHJhK-7_Rr4A
references:
- https://gobysec.net/updates#Goodwaysoft
---

# 金慧综合管理信息系统 LoginBegin SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/z4b5AUptlFH6H_4oJvTd-QHKABXSRAQHaVNjGinmji-2griEvX_1FzOkg3JTHgxVEqX1Wts2UpRMWlVSZIYmwbU3wSBTjUIUu4mNREfHJhK-7_Rr4A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,HW-2024
- **影响产品**：金慧综合管理信息系统
- **收录日期**：2024-07-30
- **PoC 状态**：Not yet public

## 描述

金慧综合管理信息系统是上海金慧软件有限公司基于多年行业系统研发和实施经验，为各类企业量身定制的一套综合性管理解决方案。该系统旨在通过信息化手段，提升企业的管理效率，优化资源配置，实现办公自动化和无纸化办公。由于金慧综合管理信息系统LoginBegin.aspx没有对外部输入的SQL语句进行严格的校验和过滤，直接带入数据库执行，导致未经身份验证的远程攻击者可以利用SQL注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Goodwaysoft
