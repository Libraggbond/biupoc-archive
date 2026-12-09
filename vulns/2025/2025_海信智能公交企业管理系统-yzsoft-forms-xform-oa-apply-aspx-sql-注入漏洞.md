---
title: 海信智能公交企业管理系统 /YZSoft/Forms/XForm/OA/apply.aspx SQL 注入漏洞
cve: ''
severity: 严重
type: AI,HW-2025,SQL注入
vendor: ''
product: 海信智能公交企业管理系统
published: '2025-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4KYFNojU-M8SUYer-UYQfOBstuheQDE0IG2oaRyRJe7L0wif1SyhSzC3V4bBb1doT2uykImk2tWgFY-rwybwNusfwWa_hdxo43Am1xnQqA4d3GnUsXWMCYvgys1TqAmSggMHxtoukx9REIHW5YabentV
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B5%B7%E4%BF%A1/%E6%B5%B7%E4%BF%A1%E6%99%BA%E8%83%BD%E5%85%AC%E4%BA%A4%E4%BC%81%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fapply.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3457427.html
- https://www.ddpoc.com/DVB-2024-8483.html
- https://cn-sec.com/archives/3452163.html
- https://nosec.org/m/share/5899.html
- https://cn-sec.com/archives/3486297.html
---

# 海信智能公交企业管理系统 /YZSoft/Forms/XForm/OA/apply.aspx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4KYFNojU-M8SUYer-UYQfOBstuheQDE0IG2oaRyRJe7L0wif1SyhSzC3V4bBb1doT2uykImk2tWgFY-rwybwNusfwWa_hdxo43Am1xnQqA4d3GnUsXWMCYvgys1TqAmSggMHxtoukx9REIHW5YabentV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：AI,HW-2025,SQL注入
- **影响产品**：海信智能公交企业管理系统
- **收录日期**：2025-07-18
- **PoC 状态**：Not yet public

## 描述

海信智能公交企业管理系统存在SQL注入漏洞，攻击者可以通过构造恶意的SQL语句，利用该漏洞获取数据库中的敏感信息，可能导致数据泄露、篡改或系统被控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E6%B5%B7%E4%BF%A1/%E6%B5%B7%E4%BF%A1%E6%99%BA%E8%83%BD%E5%85%AC%E4%BA%A4%E4%BC%81%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fapply.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3457427.html
- https://www.ddpoc.com/DVB-2024-8483.html
- https://cn-sec.com/archives/3452163.html
- https://nosec.org/m/share/5899.html
- https://cn-sec.com/archives/3486297.html
