---
title: IBM Tivoli Application Dependency Discovery Manager 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: IBM Tivoli Application Dependency Discovery Manager
published: '2025-01-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9Gj1laPnmt6DY10vol2f_OIGewk_eADKr2BjxEOSdLJWr8uuPqoZhlnwcM4KfRwkU1dOzt5UEPh2yaagOgTYCszlX1j1foBWlLCKblSz_Nsqfwle5yt6HU7cyXSr_SFg_A
references:
- https://cve.imfht.com/detail/CVE-2025-23227
- https://www.knowsafe.com/ti/info/0/993086
- https://www.ibm.com/support/pages/security-bulletin-ibm-tivoli-application-dependency-discovery-manager-vulnerable-stored-cross-site-scripting-3
- https://nvd.nist.gov/vuln/detail/CVE-2025-23227
- https://www.nsfocus.net/vulndb/114358
- https://exchange.xforce.ibmcloud.com/vulnerabilities/96920
- https://cve.imfht.com/detail/CVE-2023-47144
- https://www.ibm.com/support/pages/security-bulletin-stored-cross-site-scripting-tivoli-application-dependency-discovery-manager-cve-2020-4339
- https://nvd.nist.gov/vuln/detail/CVE-2014-6150
- https://vuldb.com/?id.293180
---

# IBM Tivoli Application Dependency Discovery Manager 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9Gj1laPnmt6DY10vol2f_OIGewk_eADKr2BjxEOSdLJWr8uuPqoZhlnwcM4KfRwkU1dOzt5UEPh2yaagOgTYCszlX1j1foBWlLCKblSz_Nsqfwle5yt6HU7cyXSr_SFg_A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：IBM Tivoli Application Dependency Discovery Manager
- **收录日期**：2025-01-25
- **PoC 状态**：Not yet public

## 描述

IBM Tivoli Application Dependency Discovery Manager（TADDM）是美国国际商业机器（IBM）公司的一套IT服务管理解决方案中的产品。该产品提供了健全的自动化应用程序映射和发现，帮助管理员了解业务应用程序的结构、状态、配置和变更历史记录。 IBM Tivoli Application Dependency Discovery Manager 7.3.0.0版本至7.3.0.11版本存在跨站脚本漏洞。攻击者利用该漏洞可以在 Web UI 中嵌入任意 JavaScript 代码，从而改变预期功能，可能导致受信任会话中的凭据泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2025-23227
- https://www.knowsafe.com/ti/info/0/993086
- https://www.ibm.com/support/pages/security-bulletin-ibm-tivoli-application-dependency-discovery-manager-vulnerable-stored-cross-site-scripting-3
- https://nvd.nist.gov/vuln/detail/CVE-2025-23227
- https://www.nsfocus.net/vulndb/114358
- https://exchange.xforce.ibmcloud.com/vulnerabilities/96920
- https://cve.imfht.com/detail/CVE-2023-47144
- https://www.ibm.com/support/pages/security-bulletin-stored-cross-site-scripting-tivoli-application-dependency-discovery-manager-cve-2020-4339
- https://nvd.nist.gov/vuln/detail/CVE-2014-6150
- https://vuldb.com/?id.293180
