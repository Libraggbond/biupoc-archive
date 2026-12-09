---
title: 平升电子水库安全监管平台 GetRecordsByTableNameAndColumns SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 平升电子水库安全监管平台
published: '2024-01-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2FkNeP48FLmNojr1BpqKsvJJoUEIiigSox9xrh-HpdlVi0cWneLWjjY6I3o3IIcgCPD0mr6UyRVUA3shPVlR1eIedYnfzTF9CWYCKudY40dds1z9vESygTJQbvPgOgK3DmF9o9t85kLS_gu9C38y
references:
- https://www.ddpoc.com/DVB-2024-6013.html
---

# 平升电子水库安全监管平台 GetRecordsByTableNameAndColumns SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2FkNeP48FLmNojr1BpqKsvJJoUEIiigSox9xrh-HpdlVi0cWneLWjjY6I3o3IIcgCPD0mr6UyRVUA3shPVlR1eIedYnfzTF9CWYCKudY40dds1z9vESygTJQbvPgOgK3DmF9o9t85kLS_gu9C38y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：平升电子水库安全监管平台
- **收录日期**：2024-01-24
- **PoC 状态**：Not yet public

## 描述

该系统/WebServices/DataBaseService.asmx/GetRecordsByTableNameAndColumns处tableName参数存在硬编码可获取认证最终导致的SQL注入漏洞，攻击者可通过该漏洞获取数据库权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6013.html
