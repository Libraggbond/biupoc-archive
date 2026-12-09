---
title: 商混ERP存在sql注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 商混ERP
published: '2024-02-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/A7FQXkOGSgScrBHD4UOq7eRlHQo1yqYE_q5LuPzj5XTClh5BuWRBwDqGKL0ghdZ5weYdT1w8Y10O
references:
- https://www.ddpoc.com/DVB-2024-6134.html
---

# 商混ERP存在sql注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/A7FQXkOGSgScrBHD4UOq7eRlHQo1yqYE_q5LuPzj5XTClh5BuWRBwDqGKL0ghdZ5weYdT1w8Y10O) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：商混ERP
- **收录日期**：2024-02-06
- **PoC 状态**：Not yet public

## 描述

杭州荷花软件有限公司开发的商混ERP系统。这套系统主要是处理建筑公司或者各项工程的搅拌站管理，内部含有销售模块、生产管理模块、实验室模块、人员管理等。该系统存在sql注入漏洞，攻击者可利用参数StockreceiveEdit的操纵进行SQL注入攻击，并可远程发起攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6134.html
