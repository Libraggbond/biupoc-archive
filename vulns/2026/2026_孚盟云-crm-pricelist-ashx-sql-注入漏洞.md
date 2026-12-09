---
title: 孚盟云 CRM PriceList.ashx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 孚盟云
product: 孚盟云CRM
published: '2026-04-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TjOfiTl4oAj36PE9gvsCBv8wWUqMhwaSfh0zdltU_LckzqcbxRkvz9WAlM54LJcAF_xgZq6nxNz8BZ2pp8NhBAN4CpXhZZGp
references:
- https://mrxn.net/jswz/fumacrm-Dingding-PriceList-sqli.html
- https://mrxn.net/tag/sql%E6%B3%A8%E5%85%A5
- https://blog.csdn.net/qq_41904294/article/details/135708887
- https://github.com/mr-xn/penetration_testing_poc
- https://www.ddpoc.com/DVB-2025-10212.html
---

# 孚盟云 CRM PriceList.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TjOfiTl4oAj36PE9gvsCBv8wWUqMhwaSfh0zdltU_LckzqcbxRkvz9WAlM54LJcAF_xgZq6nxNz8BZ2pp8NhBAN4CpXhZZGp) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：孚盟云CRM
- **收录日期**：2026-04-10
- **PoC 状态**：Not yet public

## 描述

孚盟云CRM的 /m/Dingding/Ajax/DingHandler.ashx 接口存在SQL注入漏洞，攻击者可通过 empId参数构造恶意SQL语句，获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/fumacrm-Dingding-PriceList-sqli.html
- https://mrxn.net/tag/sql%E6%B3%A8%E5%85%A5
- https://blog.csdn.net/qq_41904294/article/details/135708887
- https://github.com/mr-xn/penetration_testing_poc
- https://www.ddpoc.com/DVB-2025-10212.html
