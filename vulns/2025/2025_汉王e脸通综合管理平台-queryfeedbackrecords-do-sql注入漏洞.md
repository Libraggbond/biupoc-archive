---
title: 汉王e脸通综合管理平台 queryFeedBackRecords.do SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 汉王
product: 汉王e脸通综合管理平台
published: '2025-07-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rZ__siO3DPuxM1UPc0eUaS6aFAIVuOjOCT_dLWKbN6yHw-Y2smBNFJYajzYs5Pe7hFdtHf2Il5XRe4i_94nZYfcUWoUqaQvEVlt_k28SHwawjUFc1PT0BbFuYLy4Sb9XKh8
references:
- https://mrxn.net/jswz/hanvon-efacego-queryFeedBackRecords-sqli.html
- https://ddpoc.com/DVB-2025-9758.html
- https://cn-sec.com/archives/4303051.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://www.xtcaq.com/nd.jsp?id=9446
- https://mrxn.net/jswz/hanvon-efacego-queryOpenDoorLogs-sqli.html
- https://blog.csdn.net/murphysec/article/details/149058449
---

# 汉王e脸通综合管理平台 queryFeedBackRecords.do SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rZ__siO3DPuxM1UPc0eUaS6aFAIVuOjOCT_dLWKbN6yHw-Y2smBNFJYajzYs5Pe7hFdtHf2Il5XRe4i_94nZYfcUWoUqaQvEVlt_k28SHwawjUFc1PT0BbFuYLy4Sb9XKh8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：汉王e脸通综合管理平台
- **收录日期**：2025-07-25
- **PoC 状态**：Not yet public

## 描述

管理平台的 queryFeedBackRecords.do 接口存在 SQL 注入漏洞。攻击者可在无需认证的情况下，通过构造恶意请求参数注入恶意 SQL语句，导致数据库信息泄露、数据篡改甚至系统权限提升，影响系统数据安全和完整性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hanvon-efacego-queryFeedBackRecords-sqli.html
- https://ddpoc.com/DVB-2025-9758.html
- https://cn-sec.com/archives/4303051.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://www.xtcaq.com/nd.jsp?id=9446
- https://mrxn.net/jswz/hanvon-efacego-queryOpenDoorLogs-sqli.html
- https://blog.csdn.net/murphysec/article/details/149058449
