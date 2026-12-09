---
title: 宏景人力资源管理系统 HrpServices XXE实体注入漏洞
cve: ''
severity: 中危
type: XXE
vendor: 宏景
product: 宏景人力资源管理系统HrpServices
published: '2025-06-09 15:37:25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SUg0ZyfHvIj8yHMh6vd4zi7a-iAH9K2tyiuCa7QTG4U_fPZAS5a4qH79eu3PDXxAbbXXJkR8CsUm91FPZqqZG1kQ4D5lVO59r_F8l8G9w5aP4XPz7PT_-vE3Kw
references:
- https://mrxn.net/jswz/hjsoft-services-HrpServices-XXE.html
- https://www.ddpoc.com/DVB-2023-5108.html
- https://mrxn.net/jswz/hjsoft-HrpService-sqli.html
---

# 宏景人力资源管理系统 HrpServices XXE实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SUg0ZyfHvIj8yHMh6vd4zi7a-iAH9K2tyiuCa7QTG4U_fPZAS5a4qH79eu3PDXxAbbXXJkR8CsUm91FPZqqZG1kQ4D5lVO59r_F8l8G9w5aP4XPz7PT_-vE3Kw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XXE
- **影响产品**：宏景人力资源管理系统HrpServices
- **收录日期**：2025-06-09 15:37:25
- **PoC 状态**：Not yet public

## 描述

XXE漏洞，即XML外部实体注入漏洞，是由于应用程序处理XML输入时，未正确配置或过滤外部实体引用导致的安全漏洞。攻击者可以通过构造恶意XML数据，导致服务器端信息泄露、拒绝服务攻击、远程代码执行等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hjsoft-services-HrpServices-XXE.html
- https://www.ddpoc.com/DVB-2023-5108.html
- https://mrxn.net/jswz/hjsoft-HrpService-sqli.html
