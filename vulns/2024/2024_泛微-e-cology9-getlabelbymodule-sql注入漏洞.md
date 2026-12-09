---
title: 泛微 E-Cology9 getLabelByModule SQL注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 泛微
product: 泛微E-Cology9
published: '2024-07-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CkEUANFb-3OEhwbaw1VMnQxbUaENm0ZdgnK1Z33NoMLmHhWIJMe2xnn6qA5R92jSIVk2voNfJihpI7dQAg1OQnCD33KEzbZE73v8rQ
references:
- https://gobysec.net/updates#Weaver
---

# 泛微 E-Cology9 getLabelByModule SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CkEUANFb-3OEhwbaw1VMnQxbUaENm0ZdgnK1Z33NoMLmHhWIJMe2xnn6qA5R92jSIVk2voNfJihpI7dQAg1OQnCD33KEzbZE73v8rQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：泛微E-Cology9
- **收录日期**：2024-07-10
- **PoC 状态**：Not yet public

## 描述

泛微协同管理应用平台（e-cology）是一套兼具企业信息门户、知识管理、数据中心、工作流管理、人力资源管理、客户与合作伙伴管理、项目管理、财务管理、资产管理功能的协同商务平台。泛微 E-Cology9 存在SQL注入漏洞，攻击者除了可以利用 SQL注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进⼀步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Weaver
