---
title: 大华智慧园区综合管理平台 /portal/services/carQuery/getNewStaypointDetailQuery 文件 SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 大华
product: 大华智慧园区综合管理平台
published: '2024-05-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UJctwLf2qTzS-aHHqdfLYrlaEmo_3y8N4EDVZnfUFBNZwfqjEB-iRrZaP4mpGU02yiJE1vML9XcDcQTtMybSmq_zpEURwsmwccqzJCP2g7msz0kWKOcSpXmCX_1_CUU8WDXv6_VicHBP5kZAUTJhhUzZqoNJozcQt1klJ8P1x50YybrSP0A9BzwvY3M
references:
- https://gobysec.net/updates#Dahua
---

# 大华智慧园区综合管理平台 /portal/services/carQuery/getNewStaypointDetailQuery 文件 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UJctwLf2qTzS-aHHqdfLYrlaEmo_3y8N4EDVZnfUFBNZwfqjEB-iRrZaP4mpGU02yiJE1vML9XcDcQTtMybSmq_zpEURwsmwccqzJCP2g7msz0kWKOcSpXmCX_1_CUU8WDXv6_VicHBP5kZAUTJhhUzZqoNJozcQt1klJ8P1x50YybrSP0A9BzwvY3M) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：大华智慧园区综合管理平台
- **收录日期**：2024-05-24
- **PoC 状态**：Not yet public

## 描述

大华综合管理平台”是一款综合管理平台，具备园区运营、和智能服务等功能。平台意在协助优化园区资源分配，满足多元化的管理需求，同时通过提供智能服务，增强使用体验。​由于大华综合管理平台getNewStaypointDetailQuery接口处未对用户的输入进行过滤，直接将其拼接进了SQL查询语句中，导致系统出现SQL注入漏洞。远程未授权攻击者可利用此漏洞获取敏感信息，进一步利用可能获取目标系统权限。&nbsp;

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Dahua
