---
title: 快普M6 WebService/wsAutoComplete.asmx/GetCustomerList SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 快普M6
published: '2025-12-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XkAfM6Ffobq6D6lvn0ZQ-Tg9C5hEdNBDVS5qi2UXK_J5AiGAM8OS6x1EBtlSmzWGDIVIhkdzLMYbP1DAqNSzxRq2BHNEszY1zJg4jnQYrnFXD3nL_A3B786SvdldOBB2dBy1
references:
- https://mrxn.net/jswz/kuaipu-WebService-wsAutoComplete.html
- https://www.wlaqsys.com/archives/12795
---

# 快普M6 WebService/wsAutoComplete.asmx/GetCustomerList SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XkAfM6Ffobq6D6lvn0ZQ-Tg9C5hEdNBDVS5qi2UXK_J5AiGAM8OS6x1EBtlSmzWGDIVIhkdzLMYbP1DAqNSzxRq2BHNEszY1zJg4jnQYrnFXD3nL_A3B786SvdldOBB2dBy1) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：快普M6
- **收录日期**：2025-12-05
- **PoC 状态**：Not yet public

## 描述

快普M6是一款企业管理软件，其WebService接口wsAutoComplete.asmx中的GetCustomerList方法存在SQL注入漏洞。攻击者可以通过构造恶意的SOAP请求注入SQL语句，进而获取数据库中的敏感信息或对数据库进行未授权操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/kuaipu-WebService-wsAutoComplete.html
- https://www.wlaqsys.com/archives/12795
