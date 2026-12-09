---
title: 孚盟云CRM /m/Dingding/Ajax/AjaxCustomerList.ashx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 孚盟云
product: 孚盟云CRM
published: '2026-01-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tNb0aqg7yLBQ6EbO0OTY6BIH0wvJjJrpD9k2gtYBRUej3FlkDJvjRIx78BHDcAz31rOAc51zWT4UixFS1A5hVER61gbIfC39GM2NRPtq5r75LU8uorFGDNM
references:
- https://mrxn.net/jswz/fumacrm-Dingding-Ajax-AjaxCustomerList-sqli.html
- https://www.ddpoc.com/DVB-2025-10542.html
- https://vip.bdziyi.com/category/ldxq/page/4/
- https://www.gm7.org/archives/33957
- https://zone.ci/secarticles/wx/482102.html
---

# 孚盟云CRM /m/Dingding/Ajax/AjaxCustomerList.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tNb0aqg7yLBQ6EbO0OTY6BIH0wvJjJrpD9k2gtYBRUej3FlkDJvjRIx78BHDcAz31rOAc51zWT4UixFS1A5hVER61gbIfC39GM2NRPtq5r75LU8uorFGDNM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：孚盟云CRM
- **收录日期**：2026-01-09
- **PoC 状态**：Not yet public

## 描述

孚盟云CRM系统的/m/Dingding/Ajax/AjaxCustomerList.ashx接口存在SQL时间盲注漏洞，攻击者可通过构造恶意custFID参数注入SQL语句，利用WAITFOR DELAY实现时间延迟，获取数据库敏感信息，进一步可能导致系统被入侵控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/fumacrm-Dingding-Ajax-AjaxCustomerList-sqli.html
- https://www.ddpoc.com/DVB-2025-10542.html
- https://vip.bdziyi.com/category/ldxq/page/4/
- https://www.gm7.org/archives/33957
- https://zone.ci/secarticles/wx/482102.html
