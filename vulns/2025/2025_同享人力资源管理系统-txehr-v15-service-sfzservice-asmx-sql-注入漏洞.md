---
title: 同享人力资源管理系统-TXEHR V15 /Service/SFZService.asmx SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: 同享人力资源管理系统TXEHR
published: '2025-11-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rspSlucjIjQFYhEM9qso_gONdOWXvzJgvpW9qKmr1GsaUUh5tHtuZpJceI5nJ6mn-Rz562WTVNTQL-0bx9J3QwhI9UoWVcOlryimQudTL2cmJTrMcuuyOkRNZd1mWiYK_xdhWduZgT5H
references:
- https://blog.csdn.net/weixin_45790890/article/details/141137476
- https://www.h3c.com/cn/d_202408/2255488_30003_0.htm
- https://www.ddpoc.com/DVB-2024-7994.html
- https://github.com/DarkZ8854/ppp2/blob/main/wpoc/%E5%90%8C%E4%BA%AB%E4%BA%BA%E5%8A%9B%E7%AE%A1%E7%90%86%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0/%E5%90%8C%E4%BA%AB%E4%BA%BA%E5%8A%9B%E7%AE%A1%E7%90%86%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0SFZService.asmx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3107580.html
- https://vip.bdziyi.com/11846/
---

# 同享人力资源管理系统-TXEHR V15 /Service/SFZService.asmx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rspSlucjIjQFYhEM9qso_gONdOWXvzJgvpW9qKmr1GsaUUh5tHtuZpJceI5nJ6mn-Rz562WTVNTQL-0bx9J3QwhI9UoWVcOlryimQudTL2cmJTrMcuuyOkRNZd1mWiYK_xdhWduZgT5H) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：同享人力资源管理系统TXEHR
- **收录日期**：2025-11-28
- **PoC 状态**：Not yet public

## 描述

同享人力资源管理系统（TXEHR）是一款广泛应用于企业的人力资源管理平台。该漏洞存在于TXEHR V15版本的/SFZService.asmx接口中，攻击者可以通过构造恶意的SQL语句注入到strEmpID参数中，进而获取数据库中的敏感信息，可能导致数据泄露和系统被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/weixin_45790890/article/details/141137476
- https://www.h3c.com/cn/d_202408/2255488_30003_0.htm
- https://www.ddpoc.com/DVB-2024-7994.html
- https://github.com/DarkZ8854/ppp2/blob/main/wpoc/%E5%90%8C%E4%BA%AB%E4%BA%BA%E5%8A%9B%E7%AE%A1%E7%90%86%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0/%E5%90%8C%E4%BA%AB%E4%BA%BA%E5%8A%9B%E7%AE%A1%E7%90%86%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0SFZService.asmx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3107580.html
- https://vip.bdziyi.com/11846/
