---
title: 美特CRM sync_emp_weixin.jsp FastJson反序列化远程代码执行漏洞
cve: ''
severity: 高危
type: 远程命令执行,反序列化漏洞
vendor: 美特
product: 美特CRM
published: '2024-11-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jEqKpnzyOsR09QOXPXtsLFCQGv3MxaFBkQjA6FEtBqpZuCMTHLSsRv3uAxOtKqwhVrwYsZyxlEj4BzElX031ZZ0v9ttzeSrIBwTDw-Tid_syL2nq1H6VYwUPM5VaXSiZnylZwW8
references: []
---

# 美特CRM sync_emp_weixin.jsp FastJson反序列化远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jEqKpnzyOsR09QOXPXtsLFCQGv3MxaFBkQjA6FEtBqpZuCMTHLSsRv3uAxOtKqwhVrwYsZyxlEj4BzElX031ZZ0v9ttzeSrIBwTDw-Tid_syL2nq1H6VYwUPM5VaXSiZnylZwW8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行,反序列化漏洞
- **影响产品**：美特CRM
- **收录日期**：2024-11-05
- **PoC 状态**：Not yet public

## 描述

美特CRM（MetCRM）是一款客户关系管理软件，旨在帮助企业有效地管理与客户的关系、提高销售和客户服务效率。美特CRMsync_emp_weixin.jsp接口处使用存在漏洞 fastjson 组件，未经身份验证的远程攻击者可通过fastjson序列化漏洞对美特CRM发起攻击，执行任意代码并可获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
