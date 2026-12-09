---
title: 龙采商城系统 /coupon/auditing SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,HW-2025
vendor: ''
product: 龙采商城系统
published: '2025-07-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7oWN3IARQhv9Oojz-SPnAttkBJr_D3lc6vzUVeU0YwGc9ei79zc7lDetpk5CPBmoNXEZexo1v6Xs29q3hoHkxYNJHpsLlfZEA89s9tWNVg
references:
- https://www.ddpoc.com/DVB-2025-9076.html
- https://cn-sec.com/archives/4244671.html
- https://github.com/kk12-30/2025hvv
- https://nosec.org/m/share/5895.html
- https://cn-sec.com/archives/4255748.html
---

# 龙采商城系统 /coupon/auditing SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7oWN3IARQhv9Oojz-SPnAttkBJr_D3lc6vzUVeU0YwGc9ei79zc7lDetpk5CPBmoNXEZexo1v6Xs29q3hoHkxYNJHpsLlfZEA89s9tWNVg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,HW-2025
- **影响产品**：龙采商城系统
- **收录日期**：2025-07-14
- **PoC 状态**：Not yet public

## 描述

龙采商城系统是一款用于电子商务的综合性平台，提供商品展示、交易、订单管理等功能。系统的 /coupon/auditing 接口存在SQL注入漏洞，攻击者可以通过构造恶意SQL语句，未经授权地访问或篡改数据库中的敏感数据，可能导致数据泄露、篡改或系统服务中断。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9076.html
- https://cn-sec.com/archives/4244671.html
- https://github.com/kk12-30/2025hvv
- https://nosec.org/m/share/5895.html
- https://cn-sec.com/archives/4255748.html
