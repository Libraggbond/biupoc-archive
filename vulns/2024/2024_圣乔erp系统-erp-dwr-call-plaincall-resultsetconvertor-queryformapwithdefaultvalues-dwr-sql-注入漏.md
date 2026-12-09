---
title: 圣乔ERP系统 /erp/dwr/call/plaincall/ResultSetConvertor.queryForMapWithDefaultValues.dwr SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 圣乔ERP系统
published: '2024-12-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TQeonii37zZK-L1Lyc8A9S5qspwiPsfPU1O8S5-p6WSSaM_obScsxdvD9TUPZJuInmrICG5zAZD-ZRIdfFnGOUca9kzoZQgYKZ4Ncxc09Niqy3ca8t0V25_2yqZl-Y7JvuVSUSCQlZhtpxLp7k_KaEMG7fnR_E_ryWGWlUBw15a8
references:
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E5%9C%A3%E4%B9%94ERP/%E5%9C%A3%E4%B9%94ERP%E7%B3%BB%E7%BB%9FqueryForMapWithDefaultValues%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3590465.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%9C%A3%E4%B9%94ERP/%E5%9C%A3%E4%B9%94ERP%E7%B3%BB%E7%BB%9FqueryForMapWithDefaultValues%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8569.html
---

# 圣乔ERP系统 /erp/dwr/call/plaincall/ResultSetConvertor.queryForMapWithDefaultValues.dwr SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TQeonii37zZK-L1Lyc8A9S5qspwiPsfPU1O8S5-p6WSSaM_obScsxdvD9TUPZJuInmrICG5zAZD-ZRIdfFnGOUca9kzoZQgYKZ4Ncxc09Niqy3ca8t0V25_2yqZl-Y7JvuVSUSCQlZhtpxLp7k_KaEMG7fnR_E_ryWGWlUBw15a8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：圣乔ERP系统
- **收录日期**：2024-12-13
- **PoC 状态**：Not yet public

## 描述

圣乔ERP系统是杭州圣乔科技有限公司开发的一款企业级管理软件，旨在为企业提供一套全面、集成化的管理解决方案，帮助企业实现资源的优化配置和高效利用。该系统集成了财务、人力资源、生产、销售、供应链等多个业务模块，实现了企业内外部信息的无缝连接和实时共享。适用于各种规模的企业，特别是需要实现资源优化配置、提高运营效率和管理水平的企业。圣乔 ERP系统 /erp/dwr/call/plaincall/ResultSetConvertor.queryForMapWithDefaultValues.dwr 接口存在SQL注入漏洞，攻击者可以通过构造恶意请求，执行任意SQL语句，进而可能导致敏感信息泄露或系统被控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Sec-Fork/POC-20250106/blob/main/%E5%9C%A3%E4%B9%94ERP/%E5%9C%A3%E4%B9%94ERP%E7%B3%BB%E7%BB%9FqueryForMapWithDefaultValues%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3590465.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%9C%A3%E4%B9%94ERP/%E5%9C%A3%E4%B9%94ERP%E7%B3%BB%E7%BB%9FqueryForMapWithDefaultValues%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8569.html
