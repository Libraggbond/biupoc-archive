---
title: 金和OA-C6-incentiveplanfulfill-sql注入
cve: ''
severity: 高危
type: SQL注入
vendor: 金和
product: 金和OA
published: '2024-03-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mORqMaegZcyer9fuLSfJTO4OZI8F_u2bJ13cliHQ7okYKE0tDBJvtOBREIAMJGhlaneO4XjzlhFuPuzFLuh_zDPzWQ
references:
- https://www.ddpoc.com/DVB-2024-6485.html
---

# 金和OA-C6-incentiveplanfulfill-sql注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mORqMaegZcyer9fuLSfJTO4OZI8F_u2bJ13cliHQ7okYKE0tDBJvtOBREIAMJGhlaneO4XjzlhFuPuzFLuh_zDPzWQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：金和OA
- **收录日期**：2024-03-20
- **PoC 状态**：Not yet public

## 描述

金和OA协同办公管理系统 incentiveplanfulfill接口存在SQL注入漏洞。攻击者可以通过构造恶意的SQL语句，成功注入并执行恶意数据库操作，可能导致敏感信息泄露、数据库被篡改或其他严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6485.html
