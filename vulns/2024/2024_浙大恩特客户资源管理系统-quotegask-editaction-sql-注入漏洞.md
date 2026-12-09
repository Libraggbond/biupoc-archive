---
title: 浙大恩特客户资源管理系统 Quotegask_editAction SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 浙大恩特
product: 浙大恩特客户资源管理系统
published: '2024-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/F5XJAHSI2eCA4z_Hoqtt2KMJ0SnD3deiRSmzbId5EsVEFvHwciyIyzRoJ4a1Wf32PCOOm3jKcKe-LgkW1TAJX1I3Lj2lAWkyofv1br4b484Q1xdZORVDMD9cwnkOo0sHqAHQpVk
references:
- https://gobysec.net/updates#Entsoft
---

# 浙大恩特客户资源管理系统 Quotegask_editAction SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/F5XJAHSI2eCA4z_Hoqtt2KMJ0SnD3deiRSmzbId5EsVEFvHwciyIyzRoJ4a1Wf32PCOOm3jKcKe-LgkW1TAJX1I3Lj2lAWkyofv1br4b484Q1xdZORVDMD9cwnkOo0sHqAHQpVk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：浙大恩特客户资源管理系统
- **收录日期**：2024-04-03
- **PoC 状态**：Not yet public

## 描述

浙大恩特客户资源管理系统是一款针对企业客户资源管理的软件产品。该系统旨在帮助企业高效地管理和利用客户资源,提升销售和市场营销的效果。该系统 SQL 注入漏洞可能导致企业内部信息大面积泄露，影响业务流程的正常运转，甚至可能引发系统崩溃、权限被恶意提升等一系列严重后果。浙大恩特客户资源管理系统 Quotegask_editAction 接口存在 SQL 注入漏洞，攻击者可通过输入恶意 SQL 代码，突破系统原本设定的访问规则，未经授权访问、修改或删除数据库中的各类敏感信息，包括但不限于员工个人资料、企业核心业务数据等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Entsoft
