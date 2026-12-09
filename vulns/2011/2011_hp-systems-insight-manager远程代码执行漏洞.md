---
title: HP Systems Insight Manager远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: HP Systems Insight Manager
published: '2011-04-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VD1cDTc14Ey5tti6RRy9dyWcqT1DrANYs_PIUmmIrfNgVXTrTzSW7vmcXOi3aBbbpYx42aP9rCXHxqE3FTlV_2rVpsPbahIXYILhGbI
references:
- https://www.tenablecloud.cn/plugins/nessus/147923
- https://www.sentinelone.com/vulnerability-database/cve-2020-7200/
- https://support.hpe.com/hpesc/public/docDisplay?docId=sf000075459en_us&docLocale=en_US
- https://nvd.nist.gov/vuln/detail/CVE-2020-7200
- https://www.tenable.com/plugins/nessus/147923
- https://github.com/alexfrancow/CVE-2020-7200
- https://support.hp.com/cn-zh/document/ish_12904046-12921138-16
- https://cve.imfht.com/poc_detail/6de6ca09ce411d13fed2948d05653a1d7c1f547a
- https://www.rapid7.com/db/vulnerabilities/hpsim-cve-2020-7200/
- https://www.bleepingcomputer.com/news/security/hpe-discloses-critical-zero-day-in-server-management-software/
---

# HP Systems Insight Manager远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VD1cDTc14Ey5tti6RRy9dyWcqT1DrANYs_PIUmmIrfNgVXTrTzSW7vmcXOi3aBbbpYx42aP9rCXHxqE3FTlV_2rVpsPbahIXYILhGbI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：HP Systems Insight Manager
- **收录日期**：2011-04-30
- **PoC 状态**：Not yet public

## 描述

HP System Management Homepage（SMH）是美国惠普（HP）公司发布的一个基于Web的界面。该界面可整合和简化对运行HP-UX、Linux和Microsoft Windows操作系统的HP服务器的单系统管理过程。 Linux和Windows平台下的HP System Management Homepage存在一个安全漏洞，此漏洞允许远程攻击者以管理员特权执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.tenablecloud.cn/plugins/nessus/147923
- https://www.sentinelone.com/vulnerability-database/cve-2020-7200/
- https://support.hpe.com/hpesc/public/docDisplay?docId=sf000075459en_us&docLocale=en_US
- https://nvd.nist.gov/vuln/detail/CVE-2020-7200
- https://www.tenable.com/plugins/nessus/147923
- https://github.com/alexfrancow/CVE-2020-7200
- https://support.hp.com/cn-zh/document/ish_12904046-12921138-16
- https://cve.imfht.com/poc_detail/6de6ca09ce411d13fed2948d05653a1d7c1f547a
- https://www.rapid7.com/db/vulnerabilities/hpsim-cve-2020-7200/
- https://www.bleepingcomputer.com/news/security/hpe-discloses-critical-zero-day-in-server-management-software/
