---
title: 孚盟云 CRM /m/Dingding/Product/BusinessPriceReport.aspx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 孚盟云
product: 孚盟云CRM
published: '2026-05-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/P9YkUcxPHiElvFJbZy3-o3mzjpOr2uyqECXGz0vEHynSR1v4y4NUCjxPOLwsx-Eu8BuRJd6FbktsBq2qCnbjkIhmJS-xb3GcZGpxpcX3Rr8eBCQNepeWM242dNk5BNHrMtrIpw
references:
- https://mrxn.net/jswz/fumacrm-Dingding-Product-BusinessPriceReport-sqli.html
- https://www.gm7.org/archives/101821
- https://mrxn.net/jswz/fumacrm-Dingding-Product-BusinessPriceOk-sqli.html
- https://mrxn.net/jswz/fumacrm-Dingding-Product-BusiPriceOkPrint-sqli.html
- https://seclens.info/bulletins/273020
- https://wy876.github.io/SecAlerts/
---

# 孚盟云 CRM /m/Dingding/Product/BusinessPriceReport.aspx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/P9YkUcxPHiElvFJbZy3-o3mzjpOr2uyqECXGz0vEHynSR1v4y4NUCjxPOLwsx-Eu8BuRJd6FbktsBq2qCnbjkIhmJS-xb3GcZGpxpcX3Rr8eBCQNepeWM242dNk5BNHrMtrIpw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：孚盟云CRM
- **收录日期**：2026-05-15
- **PoC 状态**：Not yet public

## 描述

孚盟云CRM（FumaCRM）是上海孚盟软件有限公司推出的一款面向外贸企业的客户关系管理系统，提供客户管理、销售管理、邮件营销、订单管理等核心功能，广泛应用于外贸、制造、商贸等行业。孚盟云CRM的 /m/Dingding/Product/BusinessPriceReport.aspx接口存在SQL注入漏洞，攻击者可通过 templateId 参数构造恶意SQL语句，获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/fumacrm-Dingding-Product-BusinessPriceReport-sqli.html
- https://www.gm7.org/archives/101821
- https://mrxn.net/jswz/fumacrm-Dingding-Product-BusinessPriceOk-sqli.html
- https://mrxn.net/jswz/fumacrm-Dingding-Product-BusiPriceOkPrint-sqli.html
- https://seclens.info/bulletins/273020
- https://wy876.github.io/SecAlerts/
