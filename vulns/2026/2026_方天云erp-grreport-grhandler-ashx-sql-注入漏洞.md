---
title: 方天云ERP /GRReport/GRHandler.ashx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 方天云ERP
published: '2026-04-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QBkDfNTnIV9rnU7eAoGDC75_EWxVGtuMYcXuns-L5glNDyqcUIn5rlBHk7MYWrK5YKEIKvtyqsQ6PADG-lM_p13NTay2KyNwOUdOEM9mLA
references:
- https://github.com/admin772/POC/blob/main/%E6%96%B9%E5%A4%A9%E4%BA%91%E6%99%BA%E6%85%A7%E5%B9%B3%E5%8F%B0%E7%B3%BB%E7%BB%9F/%E6%96%B9%E5%A4%A9%E4%BA%91%E6%99%BA%E6%85%A7%E5%B9%B3%E5%8F%B0%E7%B3%BB%E7%BB%9FGetCompanyItem%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/ibaiw/2024Hvv/blob/main/%E6%96%B9%E5%A4%A9%E4%BA%91%E6%99%BA%E6%85%A7%E5%B9%B3%E5%8F%B0%E7%B3%BB%E7%BB%9F%20GetCustomerLinkman%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- http://download.csdn.net/blog/column/10118303/140824835
- https://www.moldde.com/h-col-258.html
- http://www.molderp.tw/h-nd-1758.html
---

# 方天云ERP /GRReport/GRHandler.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QBkDfNTnIV9rnU7eAoGDC75_EWxVGtuMYcXuns-L5glNDyqcUIn5rlBHk7MYWrK5YKEIKvtyqsQ6PADG-lM_p13NTay2KyNwOUdOEM9mLA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：方天云ERP
- **收录日期**：2026-04-30
- **PoC 状态**：Not yet public

## 描述

方天云ERP是一款企业资源计划管理系统，提供财务管理、供应链管理、生产管理、人力资源管理、客户关系管理等核心功能。方天云ERP的 /GRReport/GRHandler.ashx 接口存在SQL注入漏洞，攻击者可通过TemplateID参数构造恶意的SQL语句，利用UNION查询进行SQL注入，获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/admin772/POC/blob/main/%E6%96%B9%E5%A4%A9%E4%BA%91%E6%99%BA%E6%85%A7%E5%B9%B3%E5%8F%B0%E7%B3%BB%E7%BB%9F/%E6%96%B9%E5%A4%A9%E4%BA%91%E6%99%BA%E6%85%A7%E5%B9%B3%E5%8F%B0%E7%B3%BB%E7%BB%9FGetCompanyItem%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/ibaiw/2024Hvv/blob/main/%E6%96%B9%E5%A4%A9%E4%BA%91%E6%99%BA%E6%85%A7%E5%B9%B3%E5%8F%B0%E7%B3%BB%E7%BB%9F%20GetCustomerLinkman%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- http://download.csdn.net/blog/column/10118303/140824835
- https://www.moldde.com/h-col-258.html
- http://www.molderp.tw/h-nd-1758.html
