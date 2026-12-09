---
title: IBM TRIRIGA Application Platform 远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: IBM TRIRIGA Application Platform
published: '2014-10-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hAqgqoLvj2HodKOfnPix15DrP0AFm9BmVx6jcwLC0bBacHp-e8vEITShb1jX9eXOEBahaHO62Vj69sVWLGIEAiP4pN_Uq6EUhlkdeohKlkEO8QvT
references:
- https://www.ibm.com/support/pages/security-bulletin-tririga-vulnerable-remote-hacker-due-dom4j-open-source-0
- https://www.ibm.com/support/pages/security-bulletin-ibm-tririga-application-platform-vulnerable-cross-site-scripting-attack-login-cve-2016-0387
- https://nvd.nist.gov/vuln/detail/CVE-2012-5949
- https://www.ibm.com/support/pages/apache-log4j2-cve-2021-44228-security-vulnerability
- https://www.ibm.com/support/pages/security-bulletin-ibm-tririga-application-platform-discloses-cve-2015-0254-0
- https://avd.aliyun.com/detail?id=AVD-2017-1171
- https://www.cybersecurity-help.cz/vdb/SB2025011715
- https://www.nsfocus.net/vulndb/78533
- https://nvd.nist.gov/vuln/detail/CVE-2017-1372
- https://exchange.xforce.ibmcloud.com/vulnerabilities/175993
---

# IBM TRIRIGA Application Platform 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hAqgqoLvj2HodKOfnPix15DrP0AFm9BmVx6jcwLC0bBacHp-e8vEITShb1jX9eXOEBahaHO62Vj69sVWLGIEAiP4pN_Uq6EUhlkdeohKlkEO8QvT) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：IBM TRIRIGA Application Platform
- **收录日期**：2014-10-19
- **PoC 状态**：Not yet public

## 描述

IBM TRIRIGA Application是美国IBM公司的一套用于管理设备生命周期的系统。 IBM TRIRIGA Application Platform中存在安全漏洞。远程攻击者可借助特制的URL利用该漏洞执行任意代码。以下版本受到影响：IBM TRIRIGA Application Platform 3.3.0.2之前3.2版本和3.3版本，3.3.1.3之前3.3.1版本，3.3.2.2之前3.3.2版本，3.4.0.1之前3.4版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ibm.com/support/pages/security-bulletin-tririga-vulnerable-remote-hacker-due-dom4j-open-source-0
- https://www.ibm.com/support/pages/security-bulletin-ibm-tririga-application-platform-vulnerable-cross-site-scripting-attack-login-cve-2016-0387
- https://nvd.nist.gov/vuln/detail/CVE-2012-5949
- https://www.ibm.com/support/pages/apache-log4j2-cve-2021-44228-security-vulnerability
- https://www.ibm.com/support/pages/security-bulletin-ibm-tririga-application-platform-discloses-cve-2015-0254-0
- https://avd.aliyun.com/detail?id=AVD-2017-1171
- https://www.cybersecurity-help.cz/vdb/SB2025011715
- https://www.nsfocus.net/vulndb/78533
- https://nvd.nist.gov/vuln/detail/CVE-2017-1372
- https://exchange.xforce.ibmcloud.com/vulnerabilities/175993
