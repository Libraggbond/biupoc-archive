---
title: V2Board admin.php 越权访问漏洞
cve: ''
severity: 严重
type: 权限绕过
vendor: ''
product: V2Board
published: '2023-05-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kPjEW60aZ7ahbQiGtb3h1zLOlWZ5ehOTVTbLwv2xxRo1jR6o9mCF6QMTNJ7p3n9o9HKkA_AzNRRlCJqkvIZT
references:
- https://gobysec.net/updates#V2Board
---

# V2Board admin.php 越权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kPjEW60aZ7ahbQiGtb3h1zLOlWZ5ehOTVTbLwv2xxRo1jR6o9mCF6QMTNJ7p3n9o9HKkA_AzNRRlCJqkvIZT) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：权限绕过
- **影响产品**：V2Board
- **收录日期**：2023-05-11
- **PoC 状态**：Not yet public

## 描述

V2Board是一款稳定、简单、快速、易于使用的多代理协议管理系统。V2Board v1.6.1存在越权访问漏洞，鉴权方式变为从Redis中获取缓存判定是否存在可以调用接口，导致任意用户都可以调用管理员权限的接口获取后台权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#V2Board
