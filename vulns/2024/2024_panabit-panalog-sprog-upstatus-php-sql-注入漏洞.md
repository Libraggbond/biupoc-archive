---
title: Panabit Panalog sprog_upstatus.php SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: Panabit
published: '2024-07-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lVl_au-o2CaZC-O3_iXPLkEY10pjjT0clG-WmgJNnHr6G-M2FYgKabl9pA-D3LsKEtRfl1fyXgKv-8IS8vH7WM2U2ViVS0bYqW41
references:
- https://www.ddpoc.com/DVB-2024-7430.html
---

# Panabit Panalog sprog_upstatus.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lVl_au-o2CaZC-O3_iXPLkEY10pjjT0clG-WmgJNnHr6G-M2FYgKabl9pA-D3LsKEtRfl1fyXgKv-8IS8vH7WM2U2ViVS0bYqW41) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Panabit
- **收录日期**：2024-07-08
- **PoC 状态**：Not yet public

## 描述

Panalog大数据日志审计系统针对网络流量的信息进行日志留存，可对用户上网行为进行审计，逐渐形成大数据采集、 大数据分析、大数据整合的工作模式，为各种网络用户提供服务。该产品中 sprog_upstatus.php文件的id参数存在SQL注入漏洞，可导致数据库信息泄露从而获取敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7430.html
