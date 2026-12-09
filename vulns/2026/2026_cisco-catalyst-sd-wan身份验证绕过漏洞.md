---
title: Cisco Catalyst SD-WAN身份验证绕过漏洞
cve: ''
severity: 严重
type: 认证绕过/未认证
vendor: cisco
product: Cisco Catalyst SD-WAN
published: '2026-04-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NMWFYVxNgeihcWFF3hf1FaunMjWJ4ENFcZr96rKYOcXVRi-xUNvsp3wff3BRQEtKHpzAccFMFGNF81hUh9GsX-d1vesBYzTL
references:
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-sdwan-rpa-EHchtZk
- https://nvd.nist.gov/vuln/detail/CVE-2026-20127
- https://arcticwolf.com/resources/blog-uk/cve-2026-20127-cisco-catalyst-sd-wan-controller-authentication-bypass-vulnerability/
- https://blog.talosintelligence.com/uat-8616-sd-wan/
- https://www.tenable.com/blog/cve-2026-20127-cisco-catalyst-sd-wan-controllermanager-zero-day-authentication-bypass
- https://hadrian.io/blog/cisco-catalyst-sd-wan-authentication-bypass-exploited-in-the-wild-cve-2026-20127
- https://github.com/BugFor-Pings/CVE-2026-20127_EXP
- https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-20127
- https://socprime.com/blog/cve-2026-20127-vulnerability/
- https://www.runzero.com/blog/cisco-catalyst-sd-wan/
- https://www.sentinelone.com/vulnerability-database/cve-2026-20129/
- https://da.taichung.gov.tw/3249624/post
- https://www.ithome.com.tw/news/174227
---

# Cisco Catalyst SD-WAN身份验证绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NMWFYVxNgeihcWFF3hf1FaunMjWJ4ENFcZr96rKYOcXVRi-xUNvsp3wff3BRQEtKHpzAccFMFGNF81hUh9GsX-d1vesBYzTL) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：认证绕过/未认证
- **影响产品**：Cisco Catalyst SD-WAN
- **收录日期**：2026-04-07
- **PoC 状态**：Not yet public

## 描述

Cisco Catalyst SD-WAN Manager和Cisco Catalyst SD-WANController存在授权问题漏洞，该漏洞源于对等身份验证机制工作异常，可能导致未经验证的攻击者绕过身份验证并获取管理权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-sdwan-rpa-EHchtZk
- https://nvd.nist.gov/vuln/detail/CVE-2026-20127
- https://arcticwolf.com/resources/blog-uk/cve-2026-20127-cisco-catalyst-sd-wan-controller-authentication-bypass-vulnerability/
- https://blog.talosintelligence.com/uat-8616-sd-wan/
- https://www.tenable.com/blog/cve-2026-20127-cisco-catalyst-sd-wan-controllermanager-zero-day-authentication-bypass
- https://hadrian.io/blog/cisco-catalyst-sd-wan-authentication-bypass-exploited-in-the-wild-cve-2026-20127
- https://github.com/BugFor-Pings/CVE-2026-20127_EXP
- https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-20127
- https://socprime.com/blog/cve-2026-20127-vulnerability/
- https://www.runzero.com/blog/cisco-catalyst-sd-wan/
- https://www.sentinelone.com/vulnerability-database/cve-2026-20129/
- https://da.taichung.gov.tw/3249624/post
- https://www.ithome.com.tw/news/174227
