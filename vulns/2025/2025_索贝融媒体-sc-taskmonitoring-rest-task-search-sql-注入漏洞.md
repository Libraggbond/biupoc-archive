---
title: 索贝融媒体 /Sc-TaskMonitoring/rest/task/search SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 索贝
product: 索贝融媒体
published: '2025-05-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/95zbJ0bgSlHjRelMbJVBuajldgQd9a9LxAH44ErkSOcZLdgqeMXHOeqaOpXNirG5t0C4sgh6qrNmofW5tD3M4cXOD-N18H2XE-ne7ocl-XRCmCZEqRGXApEhVQymWwI
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%88%90%E9%83%BD%E7%B4%A2%E8%B4%9D%E6%95%B0%E7%A0%81%E7%A7%91%E6%8A%80/%E7%B4%A2%E8%B4%9D%E8%9E%8D%E5%AA%92%E4%BD%93search%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1859196223271780353
- https://cn-sec.com/archives/3425082.html
- https://www.ddpoc.com/DVB-2024-8478.html
---

# 索贝融媒体 /Sc-TaskMonitoring/rest/task/search SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/95zbJ0bgSlHjRelMbJVBuajldgQd9a9LxAH44ErkSOcZLdgqeMXHOeqaOpXNirG5t0C4sgh6qrNmofW5tD3M4cXOD-N18H2XE-ne7ocl-XRCmCZEqRGXApEhVQymWwI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：索贝融媒体
- **收录日期**：2025-05-16
- **PoC 状态**：Not yet public

## 描述

索贝融媒体系统是一款广泛应用于媒体行业的内容管理平台。该漏洞存在于 /Sc-TaskMonitoring/rest/task/search 接口中，攻击者可以通过构造恶意的SQL语句注入参数，获取数据库中的敏感信息，甚至可能导致数据库被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%88%90%E9%83%BD%E7%B4%A2%E8%B4%9D%E6%95%B0%E7%A0%81%E7%A7%91%E6%8A%80/%E7%B4%A2%E8%B4%9D%E8%9E%8D%E5%AA%92%E4%BD%93search%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1859196223271780353
- https://cn-sec.com/archives/3425082.html
- https://www.ddpoc.com/DVB-2024-8478.html
