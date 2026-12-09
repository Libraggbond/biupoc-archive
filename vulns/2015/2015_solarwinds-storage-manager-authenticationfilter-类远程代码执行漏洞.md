---
title: SolarWinds Storage Manager‘AuthenticationFilter’类远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: SolarWinds Storage Manager
published: '2015-07-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EdzDWVxvzp4wScgYqnPLhzlTtnEAe2ZeZaWJrZzgoIzUjLbAUy0s6YqfDYXdMvdyToQop2t71dO_Wo7gqpyaYjREAxp_olXNhlGDJhgYcSeUseZ_DRnGa7iWgwRJHdiDsfkRUNI_
references:
- https://www.tenable.com/plugins/nessus/77504
- https://www.tenable.com/plugins/nessus/87600
- https://avd.aliyun.com/detail?id=AVD-2015-5371
- https://nvd.nist.gov/vuln/detail/CVE-2015-5371
- https://www.zerodayinitiative.com/advisories/ZDI-15-275/
- https://www.rapid7.com/db/modules/exploit/multi/http/solarwinds_store_manager_auth_filter/
- https://www.exploit-db.com/exploits/34671
- https://github.com/advisories/GHSA-4whj-xh57-pv6v
---

# SolarWinds Storage Manager‘AuthenticationFilter’类远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EdzDWVxvzp4wScgYqnPLhzlTtnEAe2ZeZaWJrZzgoIzUjLbAUy0s6YqfDYXdMvdyToQop2t71dO_Wo7gqpyaYjREAxp_olXNhlGDJhgYcSeUseZ_DRnGa7iWgwRJHdiDsfkRUNI_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：SolarWinds Storage Manager
- **收录日期**：2015-07-06
- **PoC 状态**：Not yet public

## 描述

SolarWinds Storage Manager（STM）是美国SolarWinds公司的一套基于Web且整合了存储监控、报表、报警和预测分析等功能的数据存储管理软件。 SolarWinds Storage Manager的‘AuthenticationFilter’类中存在安全漏洞。远程攻击者可利用该漏洞上传并执行任意脚本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.tenable.com/plugins/nessus/77504
- https://www.tenable.com/plugins/nessus/87600
- https://avd.aliyun.com/detail?id=AVD-2015-5371
- https://nvd.nist.gov/vuln/detail/CVE-2015-5371
- https://www.zerodayinitiative.com/advisories/ZDI-15-275/
- https://www.rapid7.com/db/modules/exploit/multi/http/solarwinds_store_manager_auth_filter/
- https://www.exploit-db.com/exploits/34671
- https://github.com/advisories/GHSA-4whj-xh57-pv6v
