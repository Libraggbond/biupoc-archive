---
title: 天擎终端安全管理系统 getsimilarlist status SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: 天擎终端安全管理系统
published: '2023-10-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zDo156CjeteVLe_3X7aDmUSa1adIlsGetTdLwXEgOQr4UdPqY6UjNOj8K8wXEVwgXKGhVfolAvChidU25kEcUaijHAnfHhR2BGhw1b1RYin-n5uaqIiLOv_z7_LJkPrg
references:
- https://gobysec.net/updates#Tianqing
---

# 天擎终端安全管理系统 getsimilarlist status SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zDo156CjeteVLe_3X7aDmUSa1adIlsGetTdLwXEgOQr4UdPqY6UjNOj8K8wXEVwgXKGhVfolAvChidU25kEcUaijHAnfHhR2BGhw1b1RYin-n5uaqIiLOv_z7_LJkPrg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：天擎终端安全管理系统
- **收录日期**：2023-10-12
- **PoC 状态**：Not yet public

## 描述

奇安信天擎终端安全管理系统是注重实效的一体化终端安全解决方案。奇安信天擎 /api/client/getsimilarlist 路由的 status 参数存在 SQL 注入漏洞，攻击者可利用漏洞获取数据库中的敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Tianqing
