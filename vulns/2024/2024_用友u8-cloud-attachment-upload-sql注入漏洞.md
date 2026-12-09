---
title: 用友U8 Cloud attachment/upload SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友U8 Cloud
published: '2024-04-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/p5fsEVuSk1QVsnlC3ik7Iskyl6yd2Wtrb1BBHm8Da_prXxzE044Oc89oqKwWifwIcdJXWb3PeXubMeF6F25O-lpRxTaYK0ol_A
references:
- https://www.ddpoc.com/DVB-2024-6804.html
---

# 用友U8 Cloud attachment/upload SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/p5fsEVuSk1QVsnlC3ik7Iskyl6yd2Wtrb1BBHm8Da_prXxzE044Oc89oqKwWifwIcdJXWb3PeXubMeF6F25O-lpRxTaYK0ol_A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8 Cloud
- **收录日期**：2024-04-16
- **PoC 状态**：Not yet public

## 描述

用友U8Cloud upload接口存在SQL注入漏洞，该漏洞使得攻击者可以通过构造精心设计的恶意SQL语句，成功执行未经授权的数据库操作。此漏洞可能导致敏感信息泄露、数据库被篡改或其他安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6804.html
