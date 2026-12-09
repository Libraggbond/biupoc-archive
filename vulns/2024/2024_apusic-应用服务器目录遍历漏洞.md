---
title: Apusic 应用服务器目录遍历漏洞
cve: ''
severity: 高危
type: 目录遍历
vendor: 金蝶
product: Apusic应用服务器
published: '2024-07-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/43rvg8kAknMSIaFzpIVSQkaNvx_UiTDvb5X4eV9MQ7smFAaA0GcxklgyYNyGkd0Ph6Q464nrNA0zCMC2ZxLzvmNPqQ
references:
- https://gobysec.net/updates#Apusic
---

# Apusic 应用服务器目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/43rvg8kAknMSIaFzpIVSQkaNvx_UiTDvb5X4eV9MQ7smFAaA0GcxklgyYNyGkd0Ph6Q464nrNA0zCMC2ZxLzvmNPqQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：目录遍历
- **影响产品**：Apusic应用服务器
- **收录日期**：2024-07-10
- **PoC 状态**：Not yet public

## 描述

金蝶Apusic应用服务器（Apusic Application Server，AAS）是一款标准、安全、高效、集成并具丰富功能的企业级应用服务器软件，全面支持JakartaEE8/9的技术规范，提供满足该规范的Web容器、EJB容器以及WebService容器等，支持Websocket1.1、Servlet4.0、HTTP2.0等最新的技术规范，为企业级应用的便捷开发、灵活部署、可靠运行、高效管控以及快速集成等提供关键支撑。Apusic 应用服务器存在目录遍历漏洞，攻击者可能通过浏览⽬录结构，访问到某些隐秘⽂件包括配置⽂件、⽇志、源代码等，配合其它漏洞的综合利⽤，攻击者可以轻易的获取更⾼的权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Apusic
