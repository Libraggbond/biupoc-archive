---
title: SAP Sybase Event Stream Processor 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: ''
product: SAP Sybase Event Stream Processor
published: '2022-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5F77RoIIyVp5nrPM05hwMsgedbMSSuvSTJNF-h8li6QkIYjYbLStQ7GxoQh8foXS3rtlzm2UPed-RKPj93NgEgBiZMN-WRCuLte2k-XXzggJLl_RAQ
references:
- https://advisories.checkpoint.com/defense/advisories/public/2014/cpai-2014-1649.html/
- https://www.sonicwall.com/blog/sap-sybase-esp-vulnerabilities-jun-27-2014
- https://advisories.checkpoint.com/defense/advisories/public/2014/cpai-22-jun1.html/
- https://www.cisoplatform.com/profiles/blogs/sap-vulnerabilities-highlighted-in-many-cyber-security-reports
- https://autoupdate.ngfw.forcepoint.com/download/dynup/sgpkg-1959-SUMMARY.html
- https://www.hillstonenet.com/subscription-security-services/ips-update-service/3_0_3.html
---

# SAP Sybase Event Stream Processor 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5F77RoIIyVp5nrPM05hwMsgedbMSSuvSTJNF-h8li6QkIYjYbLStQ7GxoQh8foXS3rtlzm2UPed-RKPj93NgEgBiZMN-WRCuLte2k-XXzggJLl_RAQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：SAP Sybase Event Stream Processor
- **收录日期**：2022-02-08
- **PoC 状态**：Not yet public

## 描述

SAP Sybase Event Stream Processor是德国思爱普（SAP）公司的一款Sybase事件流处理器，它能够实现交易和算法监控，帮助用户监控交易性能指标，管理自动化交易战略等。 SAP Sybase Event Stream Processor中存在远程代码执行漏洞，该漏洞源于程序没有充分过用户提交的输入。攻击者可利用该漏洞在受影响应用程序上下文中执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://advisories.checkpoint.com/defense/advisories/public/2014/cpai-2014-1649.html/
- https://www.sonicwall.com/blog/sap-sybase-esp-vulnerabilities-jun-27-2014
- https://advisories.checkpoint.com/defense/advisories/public/2014/cpai-22-jun1.html/
- https://www.cisoplatform.com/profiles/blogs/sap-vulnerabilities-highlighted-in-many-cyber-security-reports
- https://autoupdate.ngfw.forcepoint.com/download/dynup/sgpkg-1959-SUMMARY.html
- https://www.hillstonenet.com/subscription-security-services/ips-update-service/3_0_3.html
