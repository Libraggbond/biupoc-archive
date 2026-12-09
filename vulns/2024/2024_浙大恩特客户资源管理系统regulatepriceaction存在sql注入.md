---
title: 浙大恩特客户资源管理系统RegulatePriceAction存在sql注入
cve: ''
severity: 高危
type: SQL注入
vendor: 浙大恩特
product: 浙大恩特客户资源管理系统
published: '2024-03-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OZmIKLMGnx7kHSlA_F0b4zuoVYVKwqEiqCOOq0Mla92_HPLlGGjdHPcQ4V9qEHQDIAb9cmlg5S3YQiMtySFwG6ZEQ1A5NCRgEgRLkHmcvSLQ6U3YLPPp5PHKApDudfGM9A
references:
- https://www.ddpoc.com/DVB-2024-6559.html
---

# 浙大恩特客户资源管理系统RegulatePriceAction存在sql注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OZmIKLMGnx7kHSlA_F0b4zuoVYVKwqEiqCOOq0Mla92_HPLlGGjdHPcQ4V9qEHQDIAb9cmlg5S3YQiMtySFwG6ZEQ1A5NCRgEgRLkHmcvSLQ6U3YLPPp5PHKApDudfGM9A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：浙大恩特客户资源管理系统
- **收录日期**：2024-03-26
- **PoC 状态**：Not yet public

## 描述

浙大恩特客户资源管理系统是一款外贸管理和外贸客户管理等功能的软件.浙大恩特客户资源管理系统存在sql注入漏洞，攻击者可以通过构造恶意的SQL语句，成功注入并执行恶意数据库操作，可能导致敏感信息泄露、数据库被篡改或其他严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6559.html
