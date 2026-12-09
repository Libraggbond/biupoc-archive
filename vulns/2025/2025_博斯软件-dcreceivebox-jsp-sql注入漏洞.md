---
title: 博斯软件 DCreceiveBox.jsp SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 博斯软件
published: '2025-04-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uJE0EOyxnPIfHv5VUr63m3We0NcZRRsHIq_gUwo2fJdcGvEmdTXmY57cUA0pLkUnstp9w3htBmTkuGja1ag-OpI53-3NpDX7
references:
- https://mrxn.net/jswz/51boss-crm-module-DCreceiveBox-sqli.html
- https://www.ddpoc.com/DVB-2025-9027.html
- https://cn-sec.com/archives/3937758.html
- https://www.wlaqsys.com/archives/12729
- https://cn-sec.com/archives/4149362.html
- https://mrxn.net/record/202503
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 博斯软件 DCreceiveBox.jsp SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uJE0EOyxnPIfHv5VUr63m3We0NcZRRsHIq_gUwo2fJdcGvEmdTXmY57cUA0pLkUnstp9w3htBmTkuGja1ag-OpI53-3NpDX7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：博斯软件
- **收录日期**：2025-04-07
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/51boss-crm-module-DCreceiveBox-sqli.html
- https://www.ddpoc.com/DVB-2025-9027.html
- https://cn-sec.com/archives/3937758.html
- https://www.wlaqsys.com/archives/12729
- https://cn-sec.com/archives/4149362.html
- https://mrxn.net/record/202503
- https://zhuanlan.zhihu.com/p/1932214870562047555
