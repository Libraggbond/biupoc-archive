---
title: 蓝凌 EIS 智慧协同平台 /third/WeChart/Pages/UniformEntry.aspx SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,HW-2025
vendor: landray
product: 蓝凌EIS智慧协同平台
published: '2025-07-17'
poc: Public
language: http
source: https://gobysec.net/updates#Landray
biupoc_url: https://poc.biu.life/ti/4mUiszl_z83dypS8afl-ESckwc9-7hiQfzwH2gzLEKguOjommM8gb0_1azYA6L0w5UOnHvzuFhYwoqHt8kYujEvLup7pb-arxNU0bBeBFCRLstP58dwNfEm8u4gD-hi5tHJrmgsCr8CteOeFDHYD4Q
references:
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEIS%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0UniformEntry.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2024-19181).md
- https://blog.csdn.net/qq_36618918/article/details/135485555
- https://cn-sec.com/archives/3899405.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEIS%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E5%A4%9A%E4%B8%AA%E6%8E%A5%E5%8F%A3SQL%E6%B3%A8%E5%85%A5.md
- https://www.ddpoc.com/DVB-2024-5897.html
- https://cn-sec.com/archives/2544293.html
- https://xsx.tw/exploit/3430/
---

# 蓝凌 EIS 智慧协同平台 /third/WeChart/Pages/UniformEntry.aspx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4mUiszl_z83dypS8afl-ESckwc9-7hiQfzwH2gzLEKguOjommM8gb0_1azYA6L0w5UOnHvzuFhYwoqHt8kYujEvLup7pb-arxNU0bBeBFCRLstP58dwNfEm8u4gD-hi5tHJrmgsCr8CteOeFDHYD4Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,HW-2025
- **影响产品**：蓝凌EIS智慧协同平台
- **收录日期**：2025-07-17
- **PoC 状态**：Public

## 描述

蓝凌 EIS 智慧协同平台是一款面向企业的智慧协同办公平台，提供高效的协同办公解决方案。该平台的 /third/WeChart/Pages/UniformEntry.aspx 接口存在 SQL 注入漏洞，攻击者可以通过构造恶意的 SQL 语句，未经授权地访问或篡改数据库中的敏感数据，可能导致数据泄露或系统被破坏。

## PoC

```http
GET /third/WeChart/Pages/UniformEntry.aspx?menuid=1' HTTP/1.1
```

独立文件：[`pocs/2025/2025_蓝凌-eis-智慧协同平台-third-wechart-pages-uniformentry-aspx-sql-注入漏洞.http`](../../pocs/2025/2025_蓝凌-eis-智慧协同平台-third-wechart-pages-uniformentry-aspx-sql-注入漏洞.http)


## 参考链接

- 来源：https://gobysec.net/updates#Landray
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEIS%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0UniformEntry.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2024-19181).md
- https://blog.csdn.net/qq_36618918/article/details/135485555
- https://cn-sec.com/archives/3899405.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEIS%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E5%A4%9A%E4%B8%AA%E6%8E%A5%E5%8F%A3SQL%E6%B3%A8%E5%85%A5.md
- https://www.ddpoc.com/DVB-2024-5897.html
- https://cn-sec.com/archives/2544293.html
- https://xsx.tw/exploit/3430/
