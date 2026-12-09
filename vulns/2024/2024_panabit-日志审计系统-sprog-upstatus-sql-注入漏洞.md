---
title: Panabit 日志审计系统 sprog_upstatus SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,HW-2024
vendor: ''
product: Panabit
published: '2024-07-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kxFAk3J0xALtWWKg817Xva26NADFOqPsZMdiiZzhbmb_mk5kN1Le1eU5Z0crPKSTmVZGEzQJlHUqfxH73Jr1LIsUe9HuxtKQrT_jy0Gpugr_lm555Q
references:
- https://gobysec.net/updates#Panabit
---

# Panabit 日志审计系统 sprog_upstatus SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kxFAk3J0xALtWWKg817Xva26NADFOqPsZMdiiZzhbmb_mk5kN1Le1eU5Z0crPKSTmVZGEzQJlHUqfxH73Jr1LIsUe9HuxtKQrT_jy0Gpugr_lm555Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,HW-2024
- **影响产品**：Panabit
- **收录日期**：2024-07-31
- **PoC 状态**：Not yet public

## 描述

Panalog大数据日志审计系统定位于将大数据产品应用于高校、 公安、 政企、 医疗、 金融、 能源等行业之中，针对网络流量的信息进行日志留存，可对用户上网行为进行审计，逐渐形成大数据采集、 大数据分析、 大数据整合的工作模式，为各种网络用户提供服务。&nbsp;Panabit&nbsp;sprog_upstatus&nbsp;接口存在 SQL 注入漏洞，可导致数据库信息泄露从而获取敏感信息，甚至可能被攻击者进一步利用造成更大危害。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Panabit
