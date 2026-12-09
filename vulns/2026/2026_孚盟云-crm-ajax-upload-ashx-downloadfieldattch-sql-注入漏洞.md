---
title: 孚盟云 CRM /Ajax/upload.ashx DownLoadFieldAttch SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 孚盟云
product: 孚盟云CRM
published: '2026-05-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KPP5TgC_hMGwhDgvjsiVnDCXt7VpSex8oJtwWMzvaYoHCtbdet6gdrid1zIwmM3ROq1oDNP3XQhsItTz3SsnS8l2TZYXL0504YslcvBfVitgkr8vOxGbtLGRKjY
references:
- https://mrxn.net/jswz/fumacrm-upload-sqli.html
---

# 孚盟云 CRM /Ajax/upload.ashx DownLoadFieldAttch SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KPP5TgC_hMGwhDgvjsiVnDCXt7VpSex8oJtwWMzvaYoHCtbdet6gdrid1zIwmM3ROq1oDNP3XQhsItTz3SsnS8l2TZYXL0504YslcvBfVitgkr8vOxGbtLGRKjY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：孚盟云CRM
- **收录日期**：2026-05-22
- **PoC 状态**：Not yet public

## 描述

孚盟云是上海孚盟软件有限公司推出的外贸企业级ERP管理平台，是外贸企业数字化转型的首选平台。该产品采用多层架构设计，涵盖客户管理、订单管理、采购管理、库存管理、财务管理等核心业务模块，支持多组织、多账簿、多币种的复杂业务场景，广泛应用于外贸、制造、电商等国民经济重点行业。孚盟云 /Ajax/upload.ashx 接口 DownLoadFieldAttch 处存在 SQL 注入漏洞，攻击者可通过该漏洞获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/fumacrm-upload-sqli.html
