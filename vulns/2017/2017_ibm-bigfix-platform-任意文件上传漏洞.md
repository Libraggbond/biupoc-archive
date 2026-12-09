---
title: IBM BigFix Platform 任意文件上传漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: ibm
product: IBM BigFix Platform
published: '2017-02-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vvAXDlKn-CpnV_uofVngfnr0vyfyhDyevQ19FDRO4pq71nk9uxUebuG15nC8ac3dG8VS3L2hamZSPsj4qmiPrd9Uy8WzbiA
references:
- https://www.exploit-db.com/exploits/47470
- https://nvd.nist.gov/vuln/detail/CVE-2019-4013
- https://www.cvedetails.com/cve/CVE-2019-4013/
- https://www.cnvd.org.cn/flaw/show/CNVD-2016-11085
- https://cve.imfht.com/detail/CVE-2016-0214
- https://www.tenable.com/plugins/nessus/124565
- https://vuldb.com/vuln/133291
- https://www.nsfocus.net/vulndb/43636
- https://advisories.checkpoint.com/defense/advisories/public/2019/cpai-2019-1485.html/
- https://www.ibm.com/support/pages/security-bulletin-security-vulnerability-has-been-identified-bigfix-platform-shipped-ibm-license-metric-tool-v9x-and-ibm-bigfix-inventory-v9x-cve-2016-6082
---

# IBM BigFix Platform 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vvAXDlKn-CpnV_uofVngfnr0vyfyhDyevQ19FDRO4pq71nk9uxUebuG15nC8ac3dG8VS3L2hamZSPsj4qmiPrd9Uy8WzbiA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：IBM BigFix Platform
- **收录日期**：2017-02-09
- **PoC 状态**：Not yet public

## 描述

IBM BigFix（前称IBM Endpoint Manager，Tivoli Endpoint Manager）是美国IBM公司的一套系统管理软件。该软件提供远程控制、补丁管理、软件分发、操作系统部署、网络访问保护等功能。 IBM BigFix Platform中存在任意文件上传漏洞。攻击者可利用该漏洞上传恶意的文件，执行任意代码。以下版本受到影响：IBM BigFix Platform 9.0，9.1，9.2，9.5。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/47470
- https://nvd.nist.gov/vuln/detail/CVE-2019-4013
- https://www.cvedetails.com/cve/CVE-2019-4013/
- https://www.cnvd.org.cn/flaw/show/CNVD-2016-11085
- https://cve.imfht.com/detail/CVE-2016-0214
- https://www.tenable.com/plugins/nessus/124565
- https://vuldb.com/vuln/133291
- https://www.nsfocus.net/vulndb/43636
- https://advisories.checkpoint.com/defense/advisories/public/2019/cpai-2019-1485.html/
- https://www.ibm.com/support/pages/security-bulletin-security-vulnerability-has-been-identified-bigfix-platform-shipped-ibm-license-metric-tool-v9x-and-ibm-bigfix-inventory-v9x-cve-2016-6082
