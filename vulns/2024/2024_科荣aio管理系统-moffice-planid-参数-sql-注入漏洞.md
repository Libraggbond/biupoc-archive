---
title: 科荣AIO管理系统 /moffice planId 参数 SQL 注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: 科荣AIO
published: '2024-11-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ceXubEc33C4xQUk9N3QYVypXfrBzQy5E2nzoqtYXd-lbDMwUBGoPEH4YlwuTpN7LG4DE6UomuWFicJW_BH34gX1dW08f2AIBOELzWUwvOUzoqbsaUwmbNw
references: []
---

# 科荣AIO管理系统 /moffice planId 参数 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ceXubEc33C4xQUk9N3QYVypXfrBzQy5E2nzoqtYXd-lbDMwUBGoPEH4YlwuTpN7LG4DE6UomuWFicJW_BH34gX1dW08f2AIBOELzWUwvOUzoqbsaUwmbNw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：科荣AIO
- **收录日期**：2024-11-01
- **PoC 状态**：Not yet public

## 描述

科荣AIO 企业⼀体化管理解决方案 通过ERPERP（进销存财务）、OAOA（办公自动化）、CRMCRM（客户关系管理）、UDPUDP（自定义平台），集电子商务平台、支付平台、ERP 平台、微信平台、移动APP 等解决了众多企业客户在管理过程中跨部门、多功能、需求多变等通用及个性化的问题。科荣AIO moffice 接口存在SQL注入漏洞，未经身份验证的远程攻击者除了可以利用&nbsp;SQL&nbsp;注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
