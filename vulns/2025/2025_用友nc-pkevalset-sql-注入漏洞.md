---
title: 用友NC pkevalset SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友NC
published: '2025-03-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PJfIg66Urr2bO7r74sEYJYRsjyDW40hd1VryQYM40xEQS12piLn0Zgn_Bv6YFFhK0Lo2PFLIzTXLpdJb
references:
- https://mrxn.net/jswz/yonyou-nc-evalschedule-pkevalset-sqli.html
- https://www.gm7.org/archives/31921
- https://bdziyi.com/60868/
- https://cn-sec.com/archives/3862629.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://mrxn.net/tag/%E7%94%A8%E5%8F%8B/page/2
---

# 用友NC pkevalset SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PJfIg66Urr2bO7r74sEYJYRsjyDW40hd1VryQYM40xEQS12piLn0Zgn_Bv6YFFhK0Lo2PFLIzTXLpdJb) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2025-03-26
- **PoC 状态**：Not yet public

## 描述

用友NC是一款企业级ERP软件，提供财务会计、采购管理、销售管理、物料管理、生产计划和人力资源管理等模块，帮助企业实现数字化转型和高效管理。用友NC存在SQL注入漏洞，攻击者可以通过该漏洞执行任意SQL语句，获取数据库中的敏感信息，甚至可能导致数据库被篡改或破坏。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-nc-evalschedule-pkevalset-sqli.html
- https://www.gm7.org/archives/31921
- https://bdziyi.com/60868/
- https://cn-sec.com/archives/3862629.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://mrxn.net/tag/%E7%94%A8%E5%8F%8B/page/2
