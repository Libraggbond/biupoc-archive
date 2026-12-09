---
title: 资管云 /adminx/user.save.php SQL 注入漏洞
cve: ''
severity: 严重
type: AI,HW-2025,SQL注入
vendor: ''
product: 资管云
published: '2025-07-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VmdpT15-CYJCW4afnRdGqfDMdfVyVdrYXxvfI3S5DYWh8qMBApvvh6uCQ2F-FrDqm3x-sb3sunHYLzgMIxNGJAAkS595nsRxpIrP
references:
- https://nosec.org/m/share/5892.html
- https://cn-sec.com/archives/4294684.html
---

# 资管云 /adminx/user.save.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VmdpT15-CYJCW4afnRdGqfDMdfVyVdrYXxvfI3S5DYWh8qMBApvvh6uCQ2F-FrDqm3x-sb3sunHYLzgMIxNGJAAkS595nsRxpIrP) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：AI,HW-2025,SQL注入
- **影响产品**：资管云
- **收录日期**：2025-07-09
- **PoC 状态**：Not yet public

## 描述

资管云系统在/adminx/user.save.php接口中存在SQL注入漏洞。攻击者可以通过构造恶意的SQL语句，利用该漏洞获取数据库中的敏感信息，例如用户凭据、系统配置等，从而可能导致数据泄露和系统被进一步攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nosec.org/m/share/5892.html
- https://cn-sec.com/archives/4294684.html
