---
title: CRMEB 开源商城 ids 参数 SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: crmeb
product: CRMEB
published: '2023-10-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NMNQ-hKB9o1YdvbynfGjXq2XlKVqnhxg5ld2pnvXwJyA2Ia0FMqT8XIk9omcB7t4VtLKMs9eZlmlG4Cvf09FnUuVt7f8xjQX_A
references:
- https://www.ddpoc.com/DVB-2023-5247.html
---

# CRMEB 开源商城 ids 参数 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NMNQ-hKB9o1YdvbynfGjXq2XlKVqnhxg5ld2pnvXwJyA2Ia0FMqT8XIk9omcB7t4VtLKMs9eZlmlG4Cvf09FnUuVt7f8xjQX_A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：CRMEB
- **收录日期**：2023-10-12
- **PoC 状态**：Not yet public

## 描述

CRMEB打通版v4是免费开源商城系统，UINAPP+thinkphp6框架商城.CRMEB打通版/api/home/products路径下的ids参数存在未经过滤的SQL语句拼接导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5247.html
