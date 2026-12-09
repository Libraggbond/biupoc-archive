---
title: HP Application Information Optimizer 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: HP Application Information Optimizer
published: '2013-12-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/aC32-ABOTmSu6cyswE-1P-ORUVU_lWKLB9iM6S2DyBsPQm1UxwTxmV8MzJBIividL5_3wHucts-rryztjvKnEXj9gXnvWpIqej0iM64Ukx3ll9k
references:
- https://support.hpe.com/hpesc/public/docDisplay?docId=c04041078&docLocale=en_US
- https://security.zone.ci/aliyun/ali_nvd/197262.html
- https://advisories.checkpoint.com/defense/advisories/public/2018/cpai-2018-0732.html/
- https://www.zerodayinitiative.com/advisories/ZDI-14-010/
- https://intel.enki-guard.com/vulnerability/CVE-2013-6203-hp-application-information-optimizer-web-console-remote-code-execution
- https://intel.enki-guard.com/?mode=vulnerabilities&q=CVE-2013-6204
---

# HP Application Information Optimizer 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aC32-ABOTmSu6cyswE-1P-ORUVU_lWKLB9iM6S2DyBsPQm1UxwTxmV8MzJBIividL5_3wHucts-rryztjvKnEXj9gXnvWpIqej0iM64Ukx3ll9k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：HP Application Information Optimizer
- **收录日期**：2013-12-29
- **PoC 状态**：Not yet public

## 描述

HP Application Information Optimizer（前称HP Database Archiving）是美国惠普（HP）公司的一套数据库优化软件。该软件可通过智能数据管理和存储功能降低结构化数据占用空间，并实现应用信息价值最大化。 HP Application Information Optimizer中的Archive Query Server中存在远程代码执行漏洞。远程攻击者可利用该漏洞执行任意代码。以下版本受到影响：HP Application Information Optimizer 6.2，6.3，6.4，7.0。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://support.hpe.com/hpesc/public/docDisplay?docId=c04041078&docLocale=en_US
- https://security.zone.ci/aliyun/ali_nvd/197262.html
- https://advisories.checkpoint.com/defense/advisories/public/2018/cpai-2018-0732.html/
- https://www.zerodayinitiative.com/advisories/ZDI-14-010/
- https://intel.enki-guard.com/vulnerability/CVE-2013-6203-hp-application-information-optimizer-web-console-remote-code-execution
- https://intel.enki-guard.com/?mode=vulnerabilities&q=CVE-2013-6204
