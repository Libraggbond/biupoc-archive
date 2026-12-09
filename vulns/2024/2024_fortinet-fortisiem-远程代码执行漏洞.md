---
title: Fortinet FortiSIEM 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: fortinet
product: Fortinet FortiSIEM
published: '2024-02-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FQ1MKYFhiiWSPUEtyX7__KkPpyS34EBBU9d7NXFqAOFvSWMMG7JrOofaxS6mBomjUnL8ohrNkJCE6C1IHP73nFNMRA
references:
- https://fortiguard.fortinet.com/psirt/FG-IR-25-772
- https://horizon3.ai/attack-research/vulnerabilities/cve-2025-64155-fortinet-fortisiem/
- https://fortiguard.fortinet.com/psirt/FG-IR-25-152
- https://nvd.nist.gov/vuln/detail/CVE-2025-64155
- https://labs.watchtowr.com/should-security-solutions-be-secure-maybe-were-all-wrong-fortinet-fortisiem-pre-auth-command-injection-cve-2025-25256/
- https://www.anquanke.com/post/id/311142
- https://www.secrss.com/articles/82128
- https://www.greenbone.net/en/blog/cve-2025-64155-fortisiem-root-rce-cvss-9-8/
- https://horizon3.ai/attack-research/disclosures/cve-2025-64155-three-years-of-remotely-rooting-the-fortinet-fortisiem/
---

# Fortinet FortiSIEM 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FQ1MKYFhiiWSPUEtyX7__KkPpyS34EBBU9d7NXFqAOFvSWMMG7JrOofaxS6mBomjUnL8ohrNkJCE6C1IHP73nFNMRA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Fortinet FortiSIEM
- **收录日期**：2024-02-06
- **PoC 状态**：Not yet public

## 描述

Fortinet FortiSIEM是美国飞塔（Fortinet）公司的一套安全信息和事件管理系统。该系统包括资产发现、工作流程自动化和统一管理等功能。 Fortinet FortiSIEM存在安全漏洞，该漏洞源于对特殊元素中和不当。攻击者利用该漏洞通过特制的API请求可以执行未经授权的代码或命令。以下版本受到影响：7.1.0版本至7.1.1版本、7.0.0版本至7.0.2版本、6.7.0版本至6.7.8版本、6.6.0版本至6.6.3版本、6.5.0版本至6.5.2版本、6.4.0版本至6.4.2版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://fortiguard.fortinet.com/psirt/FG-IR-25-772
- https://horizon3.ai/attack-research/vulnerabilities/cve-2025-64155-fortinet-fortisiem/
- https://fortiguard.fortinet.com/psirt/FG-IR-25-152
- https://nvd.nist.gov/vuln/detail/CVE-2025-64155
- https://labs.watchtowr.com/should-security-solutions-be-secure-maybe-were-all-wrong-fortinet-fortisiem-pre-auth-command-injection-cve-2025-25256/
- https://www.anquanke.com/post/id/311142
- https://www.secrss.com/articles/82128
- https://www.greenbone.net/en/blog/cve-2025-64155-fortisiem-root-rce-cvss-9-8/
- https://horizon3.ai/attack-research/disclosures/cve-2025-64155-three-years-of-remotely-rooting-the-fortinet-fortisiem/
