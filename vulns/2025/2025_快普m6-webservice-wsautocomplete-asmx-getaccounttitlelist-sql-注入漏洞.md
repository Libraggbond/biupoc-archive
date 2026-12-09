---
title: 快普M6 /WebService/wsAutoComplete.asmx/GetAccountTitleList SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: 快普M6
published: '2025-08-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1UuKDkGcBA7fm7VmQFbPpr4K6m-ryexWM3KLaZ5a9wKWenM3N6b5vL475Y7vvMOablnQBUelA7bYvpU9v_vzeX1EybF3nWysPbG-0ttXD82AjIALgMGlPIWTDBHbqdJsO0EbHn9_dw8
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-19590
- https://cn-sec.com/archives/4363299.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-09667
- https://blog.csdn.net/2401_84969291/article/details/138867396
---

# 快普M6 /WebService/wsAutoComplete.asmx/GetAccountTitleList SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1UuKDkGcBA7fm7VmQFbPpr4K6m-ryexWM3KLaZ5a9wKWenM3N6b5vL475Y7vvMOablnQBUelA7bYvpU9v_vzeX1EybF3nWysPbG-0ttXD82AjIALgMGlPIWTDBHbqdJsO0EbHn9_dw8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：快普M6
- **收录日期**：2025-08-21
- **PoC 状态**：Not yet public

## 描述

快普M6是一款企业管理软件，其接口 /WebService/wsAutoComplete.asmx/GetAccountTitleList 存在SQL注入漏洞。攻击者可以通过构造恶意的SQL语句，获取数据库中的敏感信息，可能导致数据泄露或篡改。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2024-19590
- https://cn-sec.com/archives/4363299.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-09667
- https://blog.csdn.net/2401_84969291/article/details/138867396
