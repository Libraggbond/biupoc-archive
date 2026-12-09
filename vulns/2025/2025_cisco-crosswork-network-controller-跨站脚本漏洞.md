---
title: Cisco Crosswork Network Controller 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: cisco
product: Cisco Crosswork Network Controller
published: '2025-01-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vTGZl9vLiRcXMF7OzlUkfhbJBlBIqpUOlQ25xl4Fv3ySTcxlnQBDclMd70bmoOblrMmDlRED_vB6xTEQNYWXM1W13nUWvTt9U2Em
references:
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-xwork-xss-KCcg7WwU.html
- https://cve.imfht.com/detail/CVE-2025-20123
- https://www.nsfocus.net/vulndb/112372
- https://nvd.nist.gov/vuln/detail/CVE-2025-20123
- https://www.sentinelone.com/vulnerability-database/cve-2025-20123/
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-xwork-xss-KCcg7WwU
- https://www.appsecure.security/vulnerability-database/cve-2025-20123/
---

# Cisco Crosswork Network Controller 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vTGZl9vLiRcXMF7OzlUkfhbJBlBIqpUOlQ25xl4Fv3ySTcxlnQBDclMd70bmoOblrMmDlRED_vB6xTEQNYWXM1W13nUWvTt9U2Em) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Cisco Crosswork Network Controller
- **收录日期**：2025-01-10
- **PoC 状态**：Not yet public

## 描述

Cisco Crosswork Network Controller是美国思科（Cisco）公司的一个网络控制器。 Cisco Crosswork Network Controller存在跨站脚本漏洞，该漏洞源于 Web 管理界面没有正确验证用户提供的输入。攻击者利用该漏洞在受影响的界面中执行任意脚本代码或访问敏感的基于浏览器的信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-xwork-xss-KCcg7WwU.html
- https://cve.imfht.com/detail/CVE-2025-20123
- https://www.nsfocus.net/vulndb/112372
- https://nvd.nist.gov/vuln/detail/CVE-2025-20123
- https://www.sentinelone.com/vulnerability-database/cve-2025-20123/
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-xwork-xss-KCcg7WwU
- https://www.appsecure.security/vulnerability-database/cve-2025-20123/
